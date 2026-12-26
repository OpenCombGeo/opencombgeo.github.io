from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, PathPatch
from matplotlib.path import Path as MPath
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif'})
fig,axs=plt.subplots(1,2,figsize=(10,3.8))
a=axs[0]
# Schematic planar cut-open chart, not an isometric projection.
a.add_patch(Rectangle((-2.8,-1.05),4.35,2.1,fc='#e9f1ed',ec='none'))
a.add_patch(Rectangle((1.55,-0.6),2.25,1.2,fc='#eff3f8',ec='#849da6',lw=1))
for y in [-0.38,0,0.38]:
    a.plot([1.55,3.8],[y,y],color='#c8d6dd',lw=.8)
a.plot([1.55,1.55],[-.6,.6],color='#43796e',lw=1.5)
centers=[(-1.95,.25),(-.95,-.28),(.03,.25),(.78,-.32)]
for x,y in centers:
    a.add_patch(Circle((x,y),.66,fc='none',ec='#e6b977',lw=7,alpha=.60))
    a.add_patch(Circle((x,y),.66,fc='none',ec='#936b36',lw=.85))
    a.plot(x,y,'o',color='#1d635c',ms=3)
a.add_patch(Rectangle((2.64,-.6),.42,1.2,fc='#e6b977',ec='none',alpha=.6))
a.arrow(1.9,-.85,1.5,0,head_width=.07,head_length=.13,color='#516b7a',length_includes_head=True,lw=1)
a.text(2.65,-1.10,'collar coordinate',ha='center',color='#32505d',fontsize=8)
a.text(-.7,1.20,'thick part',ha='center',color='#225f57')
a.text(2.66,.86,'thin collar',ha='center',color='#32505d')
a.set(xlim=(-2.95,4),ylim=(-1.42,1.5),aspect='equal');a.axis('off')
b=axs[1]
# A diagram of two adjacent pairs of pants, represented by tripods.
for cx in [-1.12,1.12]:
    s=1 if cx<0 else -1
    o=np.array([cx,0.])
    feet=np.array([[0,0],[cx-s*.61,.95],[cx-s*.61,-.95]])
    for q in feet:
        b.plot([o[0],q[0]],[o[1],q[1]],color='#c6ddd4',lw=33,solid_capstyle='round',zorder=1)
    for i,q in enumerate(feet):
        b.plot([o[0],q[0]],[o[1],q[1]],color='#406c63',lw=1.4,zorder=3)
        vec=q-o
        v=np.array([-vec[1],vec[0]])/np.linalg.norm(vec)*.15
        b.plot([q[0]-v[0],q[0]+v[0]],[q[1]-v[1],q[1]+v[1]],color='#815e32',lw=2,zorder=5)
        b.plot(q[0],q[1],'o',color='#815e32',ms=3,zorder=6)
        shift=np.array([-.10*s,.11 if i!=2 else -.10]);qmid=(q+o)/2+shift
        b.text(*qmid,'r',fontsize=11,color='#264e47',ha='center')
    b.plot(*o,'o',ms=5,color='#1d635c',zorder=5)
b.text(0,.27,'matched feet',ha='center',color='#82592f',fontsize=9)
b.annotate('',xy=(0,.06),xytext=(0,.21),arrowprops={'arrowstyle':'-','color':'#82592f','lw':.7})
b.text(0,-1.38,'two adjacent pants',ha='center',color='#225f57')
b.set(xlim=(-2.00,2.00),ylim=(-1.53,1.43),aspect='equal');b.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.95,wspace=.10)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
