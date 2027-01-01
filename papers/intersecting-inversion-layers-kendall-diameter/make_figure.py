"""Generate the insertion code diagram used in the paper."""
import os
from pathlib import Path
os.environ['SOURCE_DATE_EPOCH']='1798761600'
os.environ.setdefault('MPLCONFIGDIR',str(Path(__file__).resolve().parent/'.mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams.update({'pdf.fonttype':42,'mathtext.fontset':'cm'})
dark,blue,orange,gray='#123245','#00766e','#b14b17','#586f7d'
fig,ax=plt.subplots(figsize=(7.1,2.38))
fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(0,12.7),ylim=(-.5,4.35));ax.axis('off')
def label(x,y,t,col=dark,size=11,weight='normal'):
 ax.text(x,y,t,ha='center',va='center',color=col,fontsize=size,fontweight=weight)
x,y=[1,1,0,2,1],[0,2,1,1,1]
for c,head,rows in [(2.75,'Original codes',(x,y)),(9.95,'Disjoint supports',([a if a>=b else 0 for a,b in zip(x,y)],[b if b>a else 0 for a,b in zip(x,y)]))]:
 label(c,4,head,weight='bold')
 for row,vals in enumerate(rows):
  col=[blue,orange][row]
  w=[1]
  for i,t in enumerate(vals,1):w.insert(i-t,i+1)
  top=3.22-2.27*row
  label(c-1.75,top,''.join(map(str,w)),col)
  for i,t in enumerate(vals,1):
   a=c+.70*(i-2.0)
   ax.add_patch(Rectangle((a-.29,top-.33),.58,.66,fc=col if t else '#eaf0f3',ec='none'))
   label(a,top,str(t),'white' if t else gray)
   if not row:label(a,2.09,str(i),gray,10)
 label(c-1.75,2.09,'index  $i$',gray)
 label(c,-.09,'$5+5$' if c<6 else '$4+3=7$',dark,13)
ax.annotate('',xy=(7.26,2.1),xytext=(5.38,2.1),arrowprops=dict(arrowstyle='->',color=gray,lw=1.6))
label(6.36,2.62,'split',gray,10)
for ext in ('pdf','png'):fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=240)
