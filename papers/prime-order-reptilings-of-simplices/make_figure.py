"""Exact interior- and boundary-centred three-tile fans in a triangle."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42,'ps.fonttype':42})
here=Path(__file__).resolve().parent
r=np.sqrt(3);ink='#214c50';accent='#ab563b';fills=['#dceae6','#f3e7d8','#e6e9f2'];u=np.array([0.,0.])
fig,axes=plt.subplots(1,2,figsize=(6.15,2.1),gridspec_kw={'wspace':.34})
def panel(ax,fan,outs,labels):
 for k,(a,b) in enumerate(zip(fan,fan[1:])):
  pts=np.vstack([u,a,b,u]); ax.fill(*(pts.T),facecolor=fills[k],edgecolor=ink,linewidth=.9)
 pts=np.vstack([*outs,outs[0]]);ax.plot(*pts.T,c=ink,lw=1.3)
 ax.scatter(*u,c=accent,zorder=4,s=14)
 for point,name,offset in labels:
  ax.annotate('$'+name+'$',point,xytext=offset,textcoords='offset points',ha='center',va='center',color=accent if name=='u' else ink)
 ax.set_aspect('equal');ax.axis('off');ax.margins(.18)
A=np.array([-r,-1]);B=np.array([r,-1]);C=np.array([0,2])
panel(axes[0],[A,B,C,A],[A,B,C],[(A,'A',(-4,-7)),(B,'B',(5,-7)),(C,'C',(0,7)),(u,'u',(-7,1))])
A=np.array([-1.,0.]);B=np.array([2.,0.]);C=np.array([-1.,r]);M=(B+C)/2
panel(axes[1],[A,C,M,B],[A,B,C],[(A,'A',(-4,-7)),(B,'B',(3,-7)),(C,'C',(-2,7)),(M,'m',(6,6)),(u,'u',(0,-8))])
for ext in ('pdf','png'):fig.savefig(here/('figure-1.'+ext),bbox_inches='tight',pad_inches=.05,dpi=200)
