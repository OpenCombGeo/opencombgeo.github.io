"""Build the two explanatory diagrams; no computed data are used in the proof."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path
import numpy as np
from datetime import datetime, timezone

out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,
                     'mathtext.fontset':'dejavusans','axes.unicode_minus':False})
blue='#2b536e'; warm='#a94f32'; ink='#233746'; light='#d2e7ec'
fig,(left,right)=plt.subplots(1,2,figsize=(8.9,3.55),
                              gridspec_kw={'wspace':0.16,'width_ratios':[1.03,1]})
s=.79
near=np.array([[-.21,.17],[.36,-.22]])
far=np.array([[-1.31,-.23],[.04,1.15],[1.24,.34]])
p=np.array([0.,0.])
assert all(np.linalg.norm(x-p)<s for x in near) and all(np.linalg.norm(x-p)>s for x in far)
for x in near:
    left.add_patch(Circle(x,s,color=light,alpha=.52,lw=0))
for i,x in enumerate(far,1):
    left.add_patch(Circle(x,s,fill=False,color=warm,ls=(0,(4,2)),lw=1.15))
    left.plot(*x,'o',color=warm,ms=4.2)
    left.annotate('$q_'+str(i)+'$',x,xytext=(5,3),textcoords='offset points',color=warm)
for x in near:
    left.add_patch(Circle(x,s,fill=False,color=blue,lw=.9))
    left.plot(*x,'o',color=blue,ms=3.8)
left.plot(*p,'o',color=ink,ms=5.5,zorder=6)
left.annotate('$p$',p,xytext=(-10,-12),textcoords='offset points',fontsize=12,color=ink)
left.set(xlim=(-2.22,2.14),ylim=(-1.6,2.02),aspect='equal');left.axis('off')
left.set_title('A sample with three exterior balls',fontsize=11.2,fontweight='semibold',color=ink,pad=3)
# A noncollinear triple in z=0 and its two simultaneous sphere intersections.
Q=np.array([[-1.35,-.67,0.],[1.28,-.48,0.],[.31,1.20,0.]])
a=np.array([.04,.02,0.])
pp=a+[0.,0.,1.05]; pm=a-[0.,0.,1.05]
assert np.allclose(np.linalg.norm(Q-pp,axis=1),np.linalg.norm(Q-pm,axis=1))
proj=lambda a: np.array([a[0]+.33*a[1],.43*a[1]+.88*a[2]])
def line(a,b,**kw):
    seg=np.asarray([proj(a),proj(b)])
    right.plot(seg[:,0],seg[:,1],**kw)
outline=np.asarray([proj(q) for q in Q]);right.fill(outline[:,0],outline[:,1],color='#e7eef0',alpha=.8)
for i in range(3): line(Q[i],Q[(i+1)%3],color=blue,lw=1.1,zorder=2)
for i,q in enumerate(Q):
    line(pm,q,color=warm,lw=1.0,ls=(0,(3,2)))
    line(pp,q,color=blue,lw=1.15)
    xx,yy=proj(q);right.plot(xx,yy,'o',color=ink,ms=4.3)
    offsets=[(-14,-10),(3,-11),(5,0)]
    right.annotate('$q_'+str(i+1)+'$',(xx,yy),xytext=offsets[i],textcoords='offset points',color=ink)
line(pp,pm,color='#82929c',lw=.8,ls=':')
for w,label,off,col in [(pp,'$p_+$',(7,1),blue),(pm,'$p_-$',(7,-7),warm)]:
    xx,yy=proj(w);right.plot(xx,yy,'o',color=col,ms=6.5)
    right.annotate(label,(xx,yy),xytext=off,textcoords='offset points',color=col,fontsize=12)
right.set(xlim=(-1.80,1.70),ylim=(-1.30,1.35),aspect='equal');right.axis('off')
right.set_title('At most two queries for fixed radii',fontsize=11.2,fontweight='semibold',color=ink,pad=3)
fig.subplots_adjust(left=.025,right=.97,bottom=.02,top=.89)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'Title':'A sampled trace and a noncollinear triple',
       'Author':'OpenCombGeo','CreationDate':stamp,'ModDate':stamp},facecolor='white')
fig.savefig(out/'figure-1.png',dpi=180,facecolor='white',metadata={'Software':'OpenCombGeo; Matplotlib'})
plt.close(fig)
