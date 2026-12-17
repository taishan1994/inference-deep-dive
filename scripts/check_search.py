"""Check logged search coverage, not the truth of a result."""
import argparse, csv, datetime
from pathlib import Path
channels = '官方 vLLM SGLang 其他引擎 硬件算子 缓存通信 服务评测 论文 反例'.split()
fields = 'round_id date topic channel query entry status evidence_url note'.split()
states = '已核实 仅提案 未找到 无法访问 不适用'.split()
cli=argparse.ArgumentParser()
cli.add_argument('file',type=Path)
cli.add_argument('--focused', action='store_true')
args=cli.parse_args()
with args.file.open(encoding='utf-8-sig',newline='') as f:
    reader=csv.DictReader(f)
    if not set(fields).issubset(reader.fieldnames or []):
        cli.error('需要字段 '+','.join(fields))
    rows=list(reader)
if not rows: cli.error('没有检索记录')
for number,row in enumerate(rows,2):
    if any(not (row.get(k) or '').strip() for k in fields if k!='evidence_url'):
        cli.error(f'第 {number} 行缺少检索记录')
    try: datetime.date.fromisoformat(row['date'])
    except ValueError: cli.error(f'第 {number} 行日期应为 YYYY-MM-DD')
    if row['status'] not in states: cli.error(f'第 {number} 行状态应选 '+','.join(states))
    if row['status'] in states[:2] and not row['evidence_url'].startswith(('https://','http://')):
        cli.error(f'第 {number} 行需记录证据 URL')
latest=rows[-1]['round_id']
recent=[r for r in rows if r['round_id']==latest]
missing=[c for c in channels if c not in {r['channel'] for r in recent}]
if not args.focused and missing: cli.error('最后一轮缺少渠道 '+','.join(missing))
print(latest, '记录数',len(recent),'访问受阻',sum(r['status']=='无法访问' for r in recent),'未找到',sum(r['status']=='未找到' for r in recent))