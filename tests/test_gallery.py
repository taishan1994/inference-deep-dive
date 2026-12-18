import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from scripts.sync_gallery import sync, render, TARGET


class GalleryTest(unittest.TestCase):
    def test_publish_cycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / 'repo'
            remote = Path(tmp) / 'remote.git'
            run = subprocess.run

            def git(*args):
                return run(['git', *args], cwd=repo, check=True, capture_output=True).stdout

            repo.mkdir()
            git('init', '-b', 'main')
            git('config', 'user.email', 'test@example.com')
            git('config', 'user.name', 'Tester')
            git('init', '--bare', str(remote))
            git('remote', 'add', 'origin', str(remote))
            (repo / 'other').write_text('before')
            git('add', 'other')
            git('commit', '-m', 'initial')
            git('switch', '-c', 'gh-pages')
            index = '<input placeholder="搜索模型或 1 个瓶颈标题"><main><section id="old"><h2><a href="old.html">Old</a></h2><a href="old.html#b1">old</a></section></main>'
            (repo / 'index.html').write_text(index, encoding='utf8')
            git('add', 'index.html')
            git('commit', '-m', 'gallery')
            git('switch', 'main')
            git('push', 'origin', 'main', 'gh-pages')
            (repo / 'other').write_text('staged')
            git('add', 'other')
            article = '<title>Test 推理优化 瓶颈定位与分析</title><article><h1>瓶颈一｜读取</h1></article>'
            with self.assertRaises(ValueError):
                sync(repo, 'test', article.encode(), 'intro', True)

            def local(cmd, **kwargs):
                if cmd[1:3] == ['remote', 'get-url']:
                    return subprocess.CompletedProcess(cmd, 0, ('https://github.com/' + TARGET).encode())
                return run(cmd, **kwargs)

            with patch('subprocess.run', local):
                sync(repo, 'test', article.encode(), 'intro', True)
                self.assertEqual(git('show', 'origin/main:examples/test.html'), article.encode())
                self.assertEqual(git('show', 'origin/main:other'), b'before')
                self.assertEqual(git('show', ':other'), b'staged')
                updated = article.replace('</article>', '<h1>瓶颈二｜等待</h1></article>')
                sync(repo, 'test', updated.encode(), None, True)
                gallery = git('show', 'origin/gh-pages:index.html').decode()
                self.assertEqual(gallery.count('id="test"'), 1)
                for item in ['intro', '3 个瓶颈', 'old.html#b1', 'test.html#b2']:
                    self.assertIn(item, gallery)
                self.assertIn(b'id="b2"', git('show', 'origin/gh-pages:test.html'))
                refs = git('ls-remote', '--heads', 'origin')
                sync(repo, 'test', updated.encode(), None, True)
                self.assertEqual(refs, git('ls-remote', '--heads', 'origin'))
                with self.assertRaises(ValueError):
                    render(gallery, updated, 'duplicate', 'intro')
