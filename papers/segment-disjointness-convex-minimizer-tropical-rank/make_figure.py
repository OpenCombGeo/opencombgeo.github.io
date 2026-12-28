"""Explanatory projection diagram. Not a computational certificate."""
import os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
p=Path(__file__).resolve().parent
segments=[((-2,-.30),(2,.30)),((-1.65,1.35),(1.2,-1.3)),((-.2,-1.4),(1.8,1.4))]
colors=['#15786D','#B2762D','#4867A0']
fig, (a,b)=plt.subplots(2,1,figsize=(6.8,3.8),gridspec_kw={'height_ratios':[2.05,1]},sharex=True)
for seg,col in zip(segments,colors):
 x,y=np.array(seg).T
 a.plot(x,y,color=col,lw=2.2,solid_capstyle='round')
 a.scatter(x,y,s=24,color=col,zorder=3)
a.set_aspect('auto')
a.set_ylim(-1.85,1.85)
a.text(-2.23,1.66,'Segments',fontweight='semibold',va='center')
a.plot([-2.28,2.18],[-1.60,-1.60],color='#56616a',lw=.8)
a.annotate('',xy=(2.18,-1.60),xytext=(2.02,-1.60),arrowprops={'arrowstyle':'->','color':'#56616a','lw':1.})
a.text(2.15,-1.39,r'$u_{\theta}$',ha='right',va='center')
lower=max(min(q[0] for q in seg) for seg in segments)
upper=min(max(q[0] for q in seg) for seg in segments)
mid=(lower+upper)/2
b.axvspan(lower,upper,ymin=.21,ymax=.86,color='#DCE7E3',zorder=0)
for i,(seg,col) in enumerate(zip(segments,colors)):
 x0,x1=sorted(q[0] for q in seg);y=2-i
 b.plot([x0,x1],[y,y],color=col,lw=2.5,solid_capstyle='round',zorder=3)
 b.scatter([x0,x1],[y,y],color=col,s=15,zorder=4)
b.axvline(mid,color='#263C43',lw=1,ls=(0,(3,3)),zorder=1)
b.text(mid,-.68,r'$g_T(\theta)$',ha='center',va='top',color='#263C43')
b.text(-2.23,2.42,'Projected intervals',fontweight='semibold',va='center')
b.set_ylim(-1,2.65)
for ax in (a,b):
 ax.set_xlim(-2.35,2.50)
 ax.set_xticks([]);ax.set_yticks([])
 for spine in ax.spines.values():spine.set_visible(False)
fig.subplots_adjust(left=.06,right=.94,top=.96,bottom=.065,hspace=.08)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
plt.close(fig)
