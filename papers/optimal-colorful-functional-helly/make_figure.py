from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D

p=Path(__file__).resolve().parent
dark="#133f41"; a="#38678a"; b="#ad642d"; mid="#49847d"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"pdf.fonttype":42,"svg.fonttype":"none"})
fig,(l,r)=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={"wspace":.25})
for ax in (l,r):
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['left','bottom']].set_color('#80918f')
    ax.tick_params(color='#80918f',labelsize=9)
l.set_title("Two interval densities",fontweight='semibold',fontsize=12,loc='left',color=dark,pad=7)
l.fill_between([-.45,.55],[1,1],color=mid,alpha=.42,zorder=1)
l.plot([-2,-2,.55,.55],[0,1,1,0],color=a,lw=2.2)
l.plot([-.45,-.45,1.45,1.45],[0,1.44,1.44,0],color=b,lw=2.2,ls='--')
l.set(xlim=(-2.2,2),ylim=(0,1.72),xticks=[-2,0,1],yticks=[0,1,1.44],yticklabels=['0','1','1.44'],xlabel='position $x$')
l.text(-1.45,.76,'$f$',color=a,fontsize=13);l.text(.82,1.19,'$g$',color=b,fontsize=13)
r.set_title("Their lifts share a support line",fontweight='semibold',fontsize=12,loc='left',color=dark,pad=7)
r.add_patch(Polygon([(0,0),(-2,1),(.55,1)],closed=True,facecolor=a,alpha=.12,lw=0))
r.add_patch(Polygon([(0,0),(-.54,1.2),(1.74,1.2)],closed=True,facecolor=b,alpha=.12,lw=0))
r.add_patch(Polygon([(0,0),(-.45,1),(.55,1)],closed=True,facecolor=mid,alpha=.58,lw=0))
r.plot([0,-2,.55,0],[0,1,1,0],color=a,lw=2.2)
r.plot([0,-.54,1.74,0],[0,1.2,1.2,0],color=b,lw=2.2,ls='--')
r.scatter([0],[0],s=22,color=dark,zorder=5,clip_on=False)
r.text(-1.65,.77,'$U_f$',color=a,fontsize=12);r.text(.85,.96,'$U_g$',color=b,fontsize=12)
r.set(xlim=(-2.2,2),ylim=(0,1.42),xticks=[-2,0,1],yticks=[0,1,1.2],yticklabels=['0','1','1.2'],xlabel='lifted coordinate $y$',ylabel='height $t$')
fig.subplots_adjust(left=.065,right=.985,bottom=.21,top=.85)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
