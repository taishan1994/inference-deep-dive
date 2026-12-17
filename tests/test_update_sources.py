import csv
import runpy
import tempfile
import unittest
from pathlib import Path

merge = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'scripts/update_sources.py'))['merge']


class SourceTests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.index = Path(t.name) / 'sources.md'
        self.src = Path(t.name) / 'sources.csv'
        self.index.write_bytes('# 手工资料\r\n- [入口](https://example.org/shared)\r\n'.encode('utf-8-sig'))
        self.row = ['A', '2026-10-01', '报告', 'https://example.org/shared', '初版']

    def run_merge(self, *rows, dry=False):
        with self.src.open('w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f)
            w.writerow('model date title url note'.split())
            w.writerows(rows)
        return merge(self.src, self.index, dry)

    def test_cross_model(self):
        self.assertEqual(self.run_merge(self.row, ['B'] + self.row[1:]), (2, 0, 0))
        self.assertEqual(self.run_merge(['C'] + self.row[1:]), (1, 0, 0))
        self.assertEqual(self.index.read_text('utf-8-sig').count('｜初版'), 3)

    def test_revision(self):
        other = ['B'] + self.row[1:]
        self.run_merge(self.row, other)
        new = ['A', '2026-11-01（修订）', '修订版', self.row[3], '已合并']
        self.assertEqual(self.run_merge(new, other), (0, 1, 1))
        before = self.index.read_bytes()
        self.assertEqual(self.run_merge(new, other), (0, 0, 2))
        self.assertEqual(self.index.read_bytes(), before)
        self.assertIn('历史记录｜[2026-10-01 · 报告]', before.decode())
        self.assertIn('修订版', before.decode())
        self.assertIn('已合并', before.decode())
        with self.assertRaises(ValueError):
            self.run_merge(self.row)
        self.assertEqual(before, self.index.read_bytes())

    def test_notes_and_boundaries(self):
        self.run_merge(self.row, ['B'] + self.row[1:])
        row2 = self.row[:3] + ['https://example.org/other', '新增']
        self.assertEqual(self.run_merge(self.row[:-1]+['补充条件'], row2), (1, 1, 0))
        a, b = self.index.read_text('utf-8-sig').split('## B ')
        self.assertIn('补充条件', a)
        self.assertIn('新增', a)
        self.assertNotIn('新增', b)
        self.assertNotIn('历史记录', b)
        self.assertTrue(self.index.read_bytes().startswith(b'\xef\xbb\xbf'))
        self.assertIn(b'\r\n', self.index.read_bytes())

    def test_normalization(self):
        def url(u):
            return self.row[:3] + [u, '初版']
        same = url('https://EXAMPLE.ORG/shared/?utm_source=test#table')
        self.assertEqual(self.run_merge(self.row, same, url('https://example.org/shared?v=2')), (2, 0, 0))
        self.assertEqual(self.run_merge(same), (0, 0, 1))

    def test_invalid_input(self):
        before = self.index.read_bytes()
        for bad in [self.row[:-1], self.row[:-1]+['不同'], self.row[:3]+['invalid','说明']]:
            with self.assertRaises(ValueError):
                self.run_merge(self.row, bad)
        self.assertEqual(before, self.index.read_bytes())

    def test_dry_run(self):
        before = self.index.read_bytes()
        self.assertEqual(self.run_merge(self.row, dry=True), (1, 0, 0))
        self.assertEqual(before, self.index.read_bytes())


if __name__ == '__main__':
    unittest.main()
