"""Prepare or atomically publish one trusted, finalized Inference Deep Dive article."""
import argparse
import html
import os
from pathlib import Path
import re
import subprocess
import tempfile

TARGET = "taishan1994/inference-deep-dive"
SITE = "https://taishan1994.github.io/inference-deep-dive/"
NAV = """<style>html{scroll-padding-top:60px}body{overflow-wrap:anywhere}nav{background:white;border-bottom:1px solid #ddd;position:sticky;top:0;padding:12px 0;z-index:10;font:15px sans-serif}nav a{color:#116762;text-decoration:none}nav a+a{float:right}img{max-width:100%;height:auto}</style><nav><a href="./#SLUG">← 全部模型</a><a href="#">回到顶部 ↑</a></nav>"""


def render(index, article, slug, description=None):
    if not re.fullmatch(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", slug) or slug == "index":
        raise ValueError("Use a model slug such as kimi-k3.1-pro")
    title = re.search(r"<title>([^<]+) 推理优化 瓶颈定位与分析</title>", article)
    if not title or article.count("<article>") != 1 or "<nav" in article:
        raise ValueError("Expected the original wechat.html with the series title")
    if re.search(r"(?i)<(?:script|iframe|object|embed|base)\b|\son\w+\s*=|file://|javascript:|github_pat_|ghp_", article):
        raise ValueError("Inspect active content, private paths or credentials before publishing")
    images = re.findall(r"<img\b[^>]*>", article, re.I)
    if any(not re.search(r'\bsrc="data:image/(?:png|jpeg|webp);base64,', img) for img in images):
        raise ValueError("Embed all images in the original HTML")
    model = html.unescape(title[1])
    filename = slug + ".html"
    cards = list(re.finditer(r'<section id="([^"]+)">.*?</section>', index, re.S))
    if not cards or index.count("<section") != len(cards) or index.count("</main>") != 1:
        raise ValueError("Unexpected gallery template")
    current = None
    volume = len(cards) + 1
    for i, card in enumerate(cards, 1):
        name = html.unescape(re.search(r'<h2><a [^>]+>(.*?)</a>', card[0])[1])
        if card[1] == slug:
            if current or name != model:
                raise ValueError("Slug collision")
            current, volume = card, i
            if not description:
                description = html.unescape(re.search(r"<p>(.*?)</p>", card[0])[1])
        elif name.casefold() == model.casefold():
            raise ValueError("Reuse the existing slug: " + card[1])
    if not description or not description.strip():
        raise ValueError("New articles need a short --summary")
    links = []

    def anchor(match):
        n = len(links) + 1
        text = html.escape(html.unescape(match[2]))
        links.append(f'<a href="{filename}#b{n}"><b>{n:02}</b>{text}</a>')
        return match[0].replace(">", f' id="b{n}">', 1)

    page = re.sub(r'(<h[12]\b[^>]*>)瓶颈[^<｜]+｜([^<]+)', anchor, article)
    if not links or len(links) != len(re.findall(r'<h[12]\b[^>]*>瓶颈', article)):
        raise ValueError("Check heading format 瓶颈一｜具体问题")
    page = page.replace("<article>", NAV.replace("SLUG", slug) + "<article>", 1)
    block = (f'<section id="{slug}"><small>VOL. {volume:02}　 /　 {len(links)} 个瓶颈　·　{len(images)} 张图</small>'
             f'<h2><a href="{filename}">{html.escape(model)}</a></h2><p>{html.escape(description.strip())}</p>'
             f'<a class="read" href="{filename}">阅读全文　→</a><details><summary>章节目录</summary>'
             + "".join(links) + "</details></section>")
    if current:
        index = index[:current.start()] + block + index[current.end():]
    else:
        index = index.replace("</main>", block + "</main>")
    total = len(re.findall(r'\.html#b\d+"', index))
    index, changed = re.subn(r"搜索模型或 \d+ 个瓶颈标题", f"搜索模型或 {total} 个瓶颈标题", index)
    if changed != 1:
        raise ValueError("Missing search count")
    return index, page


def sync(repo, slug, raw, summary, push):
    raw = raw.replace(b"\r\n", b"\n")

    def git(*args, data=None, env=None):
        return subprocess.run(["git", *args], cwd=repo, input=data, env=env,
                              stdout=subprocess.PIPE, check=True).stdout

    def ref(name):
        return git("rev-parse", name).decode().strip()

    urls = {git("remote", "get-url", *flags, "--all", "origin").decode().strip().removesuffix(".git")
            for flags in [[], ["--push"]]}
    if not urls <= {"https://github.com/" + TARGET, "git@github.com:" + TARGET}:
        raise ValueError("Unexpected origin")
    git("fetch", "origin", "main", "gh-pages")
    main, pages = ref("origin/main"), ref("origin/gh-pages")
    filename = slug + ".html"
    index, page = render(git("show", pages + ":index.html").decode(), raw.decode("utf-8-sig"), slug, summary)
    example = "examples/" + filename
    if git("status", "--porcelain", "--", example):
        raise ValueError("Local example has edits")
    if git("ls-tree", main, "--", example):
        old = git("show", main + ":" + example).decode("utf-8-sig")
        if old.partition("<title>")[2].partition("</title>")[0] != page.partition("<title>")[2].partition("</title>")[0]:
            raise ValueError("An unrelated example already uses this filename")
    elif git("ls-tree", pages, "--", filename):
        raise ValueError("An unrelated page already uses this filename")
    updates = []
    for branch, base, files in [
        ("main", main, {example: raw}),
        ("gh-pages", pages, {"index.html": index.encode(), filename: page.encode()}),
    ]:
        changes = {path: content for path, content in files.items()
                   if not git("ls-tree", base, "--", path) or git("show", base + ":" + path) != content}
        print(branch, list(changes) or "unchanged")
        if not push or not changes:
            continue
        # Isolate the publication from the user's staged files and working tree.
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
            git("read-tree", base, env=env)
            for path, content in changes.items():
                blob = git("hash-object", "-w", "--stdin", data=content).decode().strip()
                git("update-index", "--add", "--cacheinfo", "100644", blob, path, env=env)
            tree = git("write-tree", env=env).decode().strip()
            commit = git("commit-tree", tree, "-p", base, "-m", "Publish " + slug).decode().strip()
            updates.append(commit + ":refs/heads/" + branch)
    if updates:
        git("push", "--atomic", "origin", *updates)
        if git("branch", "--show-current").strip() == b"main" and ref("HEAD") == main:
            git("merge", "--ff-only", "origin/main")
    print("https://github.com/" + TARGET + "/blob/main/" + example, SITE + filename)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", type=Path)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--slug", required=True)
    parser.add_argument("--summary")
    parser.add_argument("--push", action="store_true")
    args = parser.parse_args()
    sync(args.repo, args.slug, args.article.read_bytes(), args.summary, args.push)
