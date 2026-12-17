import base64,re,io,os,zipfile
from pathlib import Path
from markdown_it import MarkdownIt
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from PIL import Image
import argparse,html
from PIL import ImageDraw
cli=argparse.ArgumentParser(description="Build a self-contained WeChat article from article.md")
cli.add_argument("project",type=Path,nargs="?",default=Path(__file__).resolve().parent if Path(__file__).with_name("article.md").is_file() else Path.cwd())
cli.add_argument("--zip-name",help="Filename only, written beside the project")
args=cli.parse_args()
project=args.project.resolve()
os.chdir(project)
archive=args.zip_name or project.name+'.zip'
if Path(archive).name!=archive or not archive.endswith('.zip'):cli.error('Expected a .zip filename')

def encode(b):return 'data:image/png;base64,'+base64.b64encode(b).decode()
def eq(m):
    t=m[1].replace('\n',' ').replace(r'\text{',r'\mathrm{').replace('local attention','local\\ attention').replace('distributed attention','distributed\\ attention')
    t=re.sub(r'\\mathrm\{ (.*?)\}',r'\\,\\mathrm{\1}',t)
    b=io.BytesIO()
    math_to_image('$'+t+'$',b,prop=FontProperties(size=16),dpi=260,format='png',color='#192d42')
    w=Image.open(b).width
    return '<div style="margin:20px auto;text-align:center"><img alt="'+m[1].strip()+'" style="max-width:100%;width:'+str(round(w*.36))+'px" src="'+encode(b.getvalue())+'"></div>'
s=Path('article.md').read_text(encoding='utf-8-sig')
# Keep tag metadata readable in Markdown, and style each field independently in HTML.
def tag_sources(source):
    marker='**主要工程来源**'
    if marker not in source.splitlines():
        raise ValueError('标题之后缺少主要工程来源')
    before,rest=source.split(marker,1)
    if not re.fullmatch(r'# [^\n]+ 推理优化 瓶颈定位与分析',before.strip()):
        raise ValueError('请核对系列标题，删除标题和主要工程来源之间的文字')
    parts=rest.strip().split('\n\n')
    count=0
    for j,part in enumerate(parts):
        if part.startswith(('**阅读路线**','**沿请求路径排查**','---','# ')):
            break
        lines=part.splitlines()
        if not re.match(r'^\*\*\[[^]]+\]\(https?://[^)]+\)｜.+\*\*',part):
            raise ValueError(f'主要工程来源第 {j+1} 条缺少日期链接或贡献标题')
        if not re.match(r'^\*\*\[(?:\d+ 年 )?(?:\d+ 月 \d+ 日|日期未标注)',part):
            raise ValueError(f'主要工程来源第 {j+1} 条日期缺失')
        tags=re.fullmatch(r'【类型：([^【】]+)】【证据：([^【】]+)】【硬件：([^【】]+)】【框架：([^【】]+)】',lines[1].strip() if len(lines)>1 else '')
        if not tags or any(not v.strip() for v in tags.groups()):
            raise ValueError(f'主要工程来源第 {j+1} 条需按顺序标明类型、证据、硬件、框架')
        kind,proof,hardware,engine=tags.groups()
        if 'PR' in kind and not any(x in kind for x in ('草案','未合并','已合并','已关闭')):
            raise ValueError(f'第 {j+1} 条 PR 需标明状态')
        colors=[('#e7effb','#214b79'),('#e0f4ee','#105c50'),('#f4edfc','#674187'),('#fff1de','#86470b')]
        items=[]
        for field,val,(bg,fg) in zip(('类型','证据','硬件','框架'),tags.groups(),colors):
            items.append(f'<span style="display:inline-block;max-width:100%;box-sizing:border-box;overflow-wrap:anywhere;background:{bg};color:{fg};font-size:13px;line-height:1.55;padding:2px 6px;margin:3px 5px 3px 0;border-radius:4px">{field}：{html.escape(val)}</span>')
        lines[1]=''.join(items)
        parts[j]='<br>'.join(line.rstrip() for line in lines)
        count+=1
    if not count:raise ValueError('未找到主要工程来源条目')
    return before+marker+'\n\n'+'\n\n'.join(parts)+'\n'
s=tag_sources(s)
title=html.escape(re.search(r'^# (.+)$',s,re.M)[1].strip())
paths=re.findall(r'!\[[^\]]*\]\(((?:figures|originals)/\d+[a-z]?\.png)\)',s)
caps=re.findall(r'^\*图\s*(\d+[a-z]?)｜(.+?)\*\s*$',s,re.M)
if not paths or len(paths)!=len(caps) or len(paths)!=s.count('!['):
    raise ValueError('Use local numbered PNGs with one *图 N｜...* caption per image')
main=0
used=set()
for i,(path,(num,cap)) in enumerate(zip(paths,caps),1):
    if num.isdigit():main+=1
    if num in used or Path(path).stem.lstrip('0')!=num or int(re.match(r'\d+',num)[0])!=main:raise ValueError(f'Figure order at {i}: {path}, caption {num}')
    used.add(num)
    if not Path(path).is_file():raise FileNotFoundError(path)
    if not re.search(r'\d+ 月 \d+ 日|日期未标注|作者自绘',cap): print('Check figure date:',i)
for label in re.findall(r'^\*\*\[([^]]+)\]\(https?://',s,re.M):
    if not re.match(r'(\d+ 年 )?\d+ 月 \d+ 日|日期未标注',label): print('Check source date:',label)
preview=Image.new('RGB',(1360,348*((len(paths)+1)//2)),'#e6ecf1')
for j,path in enumerate(paths):
    with Image.open(path) as img:
        img.thumbnail((660,310))
        x=680*(j%2); y=348*(j//2)
        preview.paste(img,(x+(680-img.width)//2,y+25+(310-img.height)//2))
        ImageDraw.Draw(preview).text((x+12,y+4),f'Fig. {caps[j][0]}',fill='#163851',font_size=16)
preview.save('preview.jpg',quality=91)
s=re.sub(r'\\\[(.*?)\\\]',eq,s,flags=re.S)
s=re.sub(r'\\\((.*?)\\\)',r'<i>\1</i>',s)
body=MarkdownIt('commonmark',{'html':True}).enable('table').render(s)
body=re.sub(r'src="((?:figures|originals)/\d+[a-z]?.png)"',lambda m:'style="width:100%;display:block;margin:20px auto 0" src="'+encode(Path(m[1]).read_bytes())+'"',body)
styles={'h1':'font-size:22px;color:#183855;line-height:1.55;margin:34px 0 18px','h2':'font-size:19px;color:#15645d;margin:26px 0 14px','h3':'font-size:17px;color:#244669','p':'margin:14px 0','em':'font-size:14px;line-height:1.6;color:#50667c;font-style:normal','strong':'color:#0c5552','table':'font-size:13px;border-collapse:collapse;width:100%;line-height:1.55;overflow-wrap:anywhere','th':'background:#e8f1fa;color:#223d59;padding:6px;border:1px solid #becfdc','td':'padding:6px;border:1px solid #cdd9e2','pre':'white-space:pre-wrap;overflow-wrap:anywhere;background:#f2f6fa;padding:12px;font-size:13px;line-height:1.5','hr':'border:none;border-top:1px solid #dce3ec;margin:32px 0'}
for tag,sty in styles.items():
 body=re.sub('<'+tag+r'(?: style="([^"]*)")?>',lambda m:'<'+tag+' style="'+sty+';'+(m[1] or '')+'">',body)
Path('wechat.html').write_text('''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'''+title+'''</title><style>body{max-width:790px;margin:auto;padding:18px}article{font:17px/1.88 "Microsoft YaHei",sans-serif;color:#213348}a{color:#235d89} @media print{tr,img{break-inside:avoid}h1,h2,h3{break-after:avoid}}</style><article>'''+body+'''</article></html>''',encoding='utf8')
if body.count('src="data:image/png;base64,')<len(paths):raise ValueError("Missing embedded PNG")
files={Path(n) for n in ['wechat.html','article.md','preview.jpg']}
for n in paths:
    for ext in ['.png','.pdf','.svg']:
        item=Path(n).with_suffix(ext)
        if item.is_file():files.add(item)
for pattern in ['draw*.py','*.csv','sources/**/*.py','sources/**/*.md','sources/**/*.csv']:
    files.update(Path('.').glob(pattern))
with zipfile.ZipFile(project.parent/archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(files):
        if p.is_file() and project in p.resolve().parents:z.write(p,project.name+'/'+p.as_posix())
    z.write(Path(__file__).resolve(),project.name+'/publish.py')
print(f'{len(paths)} figures, {len(caps)} captions, {len(files)+1} files. {project.parent/archive}')
