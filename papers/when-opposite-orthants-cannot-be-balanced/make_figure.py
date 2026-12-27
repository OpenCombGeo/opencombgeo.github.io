"""Reproduce the two explanatory diagrams; no empirical data or search is used."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FixedLocator,FixedFormatter
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42,'font.size':9})
teal='#005858'; orange='#a24827'; dark='#26363a'; gray='#66747a'
fig,(a,b)=plt.subplots(1,2,figsize=(8.0,2.52),gridspec_kw={'width_ratios':[.85,1.34]},constrained_layout=True)
for sx,sy in [(1,1),(-1,1),(-1,-1),(1,-1)]:
    xx=0 if sx==1 else -1; yy=0 if sy==1 else -1
    a.add_patch(Rectangle((xx,yy),1,1,fc=('#bed9d3' if sx==sy else '#f7e6da'),ec='white',lw=1))
    a.text(.5*sx,.5*sy,r'$3/8$' if sx==sy else r'$1/8$',ha='center',va='center',color=dark,fontsize=12)
a.plot([-1.06,1.07],[0,0],color=dark,lw=1);a.plot([0,0],[-1.06,1.06],color=dark,lw=1)
a.set(xlim=(-1.12,1.12),ylim=(-1.12,1.12),aspect='equal');a.axis('off')
a.set_title('(a) Opposite pairs',loc='left',fontsize=11)
d=list(range(3,9))
b.plot(d,[2**(j-1) for j in d],marker='o',ms=4,lw=1.6,c=teal,label='Odd moments')
b.plot(d,[j*(j+1)/2 for j in d],marker='s',ms=3.5,ls='--',lw=1.2,c=orange,label='Orthogonal parameters')
b.plot(d,[j*j for j in d],marker='^',ms=3.5,ls=':',lw=1.5,c=gray,label='Oblique parameters')
b.set_yscale('log',base=2);b.set(xticks=d,ylim=(3.1,170),xlim=(2.84,8.15),xlabel='Dimension',ylabel='Count')
b.yaxis.set_major_locator(FixedLocator([4,8,16,32,64,128]));b.yaxis.set_major_formatter(FixedFormatter(['4','8','16','32','64','128']))
b.spines[['right','top']].set_visible(False);b.spines[['left','bottom']].set_color('#9ca6a6')
b.legend(loc='upper left',fontsize=7.6,frameon=False,borderpad=0.1,labelspacing=.23)
b.set_title('(b) Full systems of cuts',loc='left',fontsize=11)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')

