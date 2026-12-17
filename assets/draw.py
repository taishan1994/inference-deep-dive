from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Rectangle,FancyArrowPatch
from PIL import Image
import os
os.chdir(Path(__file__).parent)
Path('figures').mkdir(exist_ok=True)
mpl.rcParams.update({'font.family':['Times New Roman','STIXGeneral','DejaVu Serif'],'mathtext.fontset':'stix','svg.fonttype':'path','pdf.fonttype':42})
I='#17293A';L='#536880'
pal=[('#f3f5f8','#788799'),('#e1effc','#3169A2'),('#eee6fa','#7650a2'),('#fff0de','#b35c12'),('#ddf3ee','#137760')]
def txt(x,y,s,z=15,c=I,b=False,it=False):
 a.text(x,y,s,ha='center',va='center',fontsize=z,color=c,weight='bold' if b else 'normal',style='italic' if it else 'normal')
def line(x,y,X,Y,arrow=False,c=L,dash=False):
 if arrow:a.add_patch(FancyArrowPatch((x,y),(X,Y),arrowstyle='-|>',mutation_scale=10,color=c,lw=1,shrinkA=0,shrinkB=0))
 else:a.plot([x,X],[y,Y],color=c,lw=.85,ls=(0,(4,4)) if dash else '-')
def down(x,y,Y,c=L):line(x,y,x,Y,True,c)
def box(x,y,w,s,p=0,h=36,z=15):
 f,c=pal[p];a.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0,rounding_size=4',fc=f,ec=c,lw=1));txt(x,y,s,z)
def cells(x,y,w,n,p,mask=None,h=23):
 for j in range(n):
  l=x-w/2+j*w/n;v=p if mask is None or j in mask else 0
  if isinstance(v,list):v=v[j]
  f,c=pal[v];a.add_patch(Rectangle((l+1,y-h/2),w/n-2,h,fc=f,ec=c if v else '#bdc8d3',lw=.85))
  if v:a.add_patch(Rectangle((l+1,y+h/2-3.5),w/n-2,3.5,color=c,lw=0))
def start(title,titles,foot,H=540):
 global f,a
 f=plt.figure(figsize=(10,H/100));a=f.add_axes([0,0,1,1]);a.set(xlim=(0,1000),ylim=(H,0));a.axis('off')
 txt(500,20,title,15,L,it=True);line(16,40,984,40,c='#a5b4c5')
 for j,s in enumerate(titles):
  x=1000/len(titles)
  if j:line(x*j,52,x*j,H-45,c='#abbdd0',dash=True)
  txt(x*(j+.5),66,'('+chr(97+j)+')  '+s,18,b=True)
 txt(500,H-20,foot,13.5,L,it=True)
def save(i):
 for fmt in ['png','svg','pdf']:f.savefig(f'figures/{i:02}.{fmt}',dpi=240,facecolor='white')
 plt.close(f)
def panel(x,y,w,h,p):
 a.add_patch(Rectangle((x,y),w,h,facecolor=pal[p][0],edgecolor=pal[p][1],lw=1))
def twobar(x,base,title,v1,v2,u):
 txt(x,112,title,15,b=True)
 for j,v in enumerate([v1,v2]):
  X=x-93+186*j;h=133*v/max(v1,v2)
  panel(X-57,base-h,114,h,[1,4][j]);txt(X,base-h-18,str(v)+u,15,b=True)
  txt(X,base+25,['Baseline','Optimized'][j],14,L)
 line(x-200,base,x+200,base)

# Replace examples below with diagrams and data for this article.
start('MI355X   /   c192 stress test   /   3 draft tokens',['Reserve at prefill admission','Reserve at prefill completion'],'Orange marks reserved but unwritten destination blocks. Timelines are schematic.',365)
for i,x in enumerate([250,750]):
 box(x-67,121,258,'Prefill compute',1)
 box(x+137,121,121,'Transfer',2)
 if not i:box(x-67,185,258,'Reserved, waiting',3)
 else:box(x-67,185,258,'Available to others',0)
 box(x+137,185,121,'Receive',4)
 down(x+137,139,167)
 txt(x,251,['27.0','0.1'][i]+' requests with empty blocks',15,b=True)
 txt(x,291,['53%','7%'][i]+' of time at ≥95% KV usage',15,pal[3 if i==0 else 4][1],True)
save(1)
start('AMD + vLLM   /   Scheduling after a host cache hit',['Restore to admission','Arrival to first token'],'Post-restore waiting is part of TTFT. The two savings should not be added.',404)
twobar(250,308,'Queue delay',2.41,0.80,' s')
twobar(750,308,'Host-hit TTFT',6.08,4.42,' s')
save(2)
