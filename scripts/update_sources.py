"""Upsert research sources by model and normalized URL. Standard library only."""
import argparse
import csv
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

FIELDS = 'model date title url note'.split()
SECTION = re.compile(r'## (.+?) 调研来源\s*$')
ENTRY = re.compile(r'- \[(.+?)\]\((https?://[^\s)]+)\)｜(.*)$')
HISTORY = '  - 历史记录｜'


def key(url):
    u = urlsplit(url)
    if u.scheme not in ('http', 'https') or not u.hostname or re.search(r'[\s<>]', url):
        raise ValueError(f'无效 URL {url!r}')
    query = sorted((k, v) for k, v in parse_qsl(u.query, keep_blank_values=True)
                   if not k.lower().startswith('utm_') and k.lower() not in ('gclid', 'fbclid'))
    return u.netloc.lower(), u.path.rstrip('/'), tuple(query)


def read_rows(src):
    records = {}
    with src.open(encoding='utf-8-sig', newline='') as f:
        rows = csv.DictReader(f)
        if not set(FIELDS).issubset(rows.fieldnames or []):
            raise ValueError('缺少 CSV 列，请使用 ' + ','.join(FIELDS))
        for row in rows:
            values = [(row[k] or '').strip() for k in FIELDS]
            if not all(values) or any('\n' in v or '\r' in v for v in values):
                raise ValueError(f'第 {rows.line_num} 行存在空字段或换行')
            model, date, title, url, note = values
            url = url.replace('(', '%28').replace(')', '%29')
            ident = (model, key(url))
            data = (date + ' · ' + title, note)
            if ident in records and records[ident][0] != data:
                raise ValueError(f'第 {rows.line_num} 行同一模型与 URL 有冲突，请保留一条当前记录')
            records.setdefault(ident, (data, url))
    return records


def merge(src, index, dry_run=False):
    src, index = Path(src), Path(index)
    raw = index.read_bytes()
    text = raw.decode('utf-8-sig')
    newline = '\r\n' if '\r\n' in text else '\n'
    lines = text.splitlines()
    records = read_rows(src)
    ends, entries = {}, {}
    model = None
    for i, line in enumerate(lines):
        if re.match(r'^#{1,6}\s', line):
            if model is not None:
                ends[model] = i
            heading = SECTION.fullmatch(line)
            model = heading[1] if heading else None
            if model in ends:
                raise ValueError(f'模型分组重复，请核对 {model}')
        elif model and (entry := ENTRY.fullmatch(line)):
            ident = (model, key(entry[2]))
            if ident in entries:
                raise ValueError(f'第 {i+1} 行重复，请核对 {model} {entry[2]}')
            entries[ident] = (i, entry)
    if model is not None:
        ends[model] = len(lines)

    additions, changes = {}, {}
    unchanged = 0
    for ident, (data, url) in records.items():
        label, note = data
        line = f'- [{label}]({url})｜{note}'
        if ident not in entries:
            additions.setdefault(ident[0], []).append(line)
            continue
        i, old = entries[ident]
        if data == (old[1], old[3]):
            unchanged += 1
            continue
        for previous in range(i + 1, len(lines)):
            if not lines[previous].startswith(HISTORY):
                break
            item = ENTRY.fullmatch('- ' + lines[previous][len(HISTORY):])
            if item and data == (item[1], item[3]):
                raise ValueError(f'{ident[0]} {url} 与历史版本相同，请核实并注明本次修订日期与原因')
        # Keep the previous citation intact, without treating it as a current record.
        changes[i] = [line, HISTORY + lines[i][2:]]

    inserts = {}
    for model, new in additions.items():
        pos = ends.get(model, len(lines))
        block = inserts.setdefault(pos, [])
        if model not in ends:
            block.extend(['', '## ' + model + ' 调研来源', ''])
        elif pos and lines[pos - 1].strip():
            block.append('')
        block.extend(new)
        if pos < len(lines):
            block.append('')

    counts = (sum(map(len, additions.values())), len(changes), unchanged)
    if (inserts or changes) and not dry_run:
        result = []
        for i, line in enumerate(lines):
            result.extend(inserts.get(i, []))
            result.extend(changes.get(i, [line]))
        result.extend(inserts.get(len(lines), []))
        encoding = 'utf-8-sig' if raw.startswith(b'\xef\xbb\xbf') else 'utf-8'
        payload = (newline.join(result) + newline).encode(encoding)
        with tempfile.NamedTemporaryFile(dir=index.parent, delete=False) as f:
            temp = Path(f.name)
        try:
            temp.write_bytes(payload)
            if index.read_bytes() != raw:
                raise RuntimeError('索引已变更，请重新执行')
            os.replace(temp, index)
        finally:
            temp.unlink(missing_ok=True)
    print(index, '[dry-run]' if dry_run else '', 'added', counts[0],
          'updated', counts[1], 'unchanged', counts[2])
    return counts


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('csv', type=Path)
    cli.add_argument('--dry-run', action='store_true', help='只统计，不写入索引')
    args = cli.parse_args()
    merge(args.csv, Path(__file__).resolve().parents[1] / 'references/sources.md', args.dry_run)
