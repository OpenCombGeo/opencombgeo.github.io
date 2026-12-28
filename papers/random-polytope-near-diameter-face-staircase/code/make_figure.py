"""Reproduce the schematic (not simulated data)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
import numpy as np
from datetime import datetime, timezone
p=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.titlesize':11})
fig,axs=plt.subplots(1,3,figsize=(10.2,3.2))
dark='#263946'; blue='#407ca2'; amber='#c98531'; green='#428571'
for ax in axs[:2]:
    ax.set_aspect('equal'); ax.set_xlim(-.16,1.16); ax.set_ylim(-.19,1.12); ax.axis('off')
    ax.add_patch(Rectangle((0,0),1,1,fill=False,edgecolor=dark,lw=1.6))
a=axs[0]
w=.10
for x,y,width,height in [(0,0,w,1),(1-w,0,w,1),(0,0,1,w),(0,1-w,1,w)]:
    a.add_patch(Rectangle((x,y),width,height,color=blue,alpha=.16,lw=0))
for x,y in [(0,0),(1-w,0),(0,1-w),(1-w,1-w)]:
    a.add_patch(Rectangle((x,y),w,w,color=amber,alpha=.65,lw=0))
a.text(.5,-.13,'edge strips and corner squares',ha='center',color=dark,fontsize=9)
a.set_title('(a) Exact face types',color=dark)
a=axs[1]
verts=np.array([[0,0],[1,0],[0,1],[1,1]],float)
for i in range(4):
    for j in range(i):
        a.plot(verts[[i,j],0],verts[[i,j],1],color=amber,lw=1.5,zorder=1,alpha=.9)
a.scatter(verts[:,0],verts[:,1],s=70,color=amber,edgecolors='white',linewidths=.8,zorder=3)
sides=np.array([[0,.5],[1,.5],[.5,0],[.5,1]])
a.plot(sides[:2,0],sides[:2,1],color=blue,lw=1.4,ls='--',zorder=2)
a.plot(sides[2:,0],sides[2:,1],color=blue,lw=1.4,ls='--',zorder=2)
a.scatter(sides[:,0],sides[:,1],s=55,color=blue,edgecolors='white',linewidths=.8,zorder=3)
a.text(.5,-.13,'representative edges in $H_1,H_2$',ha='center',color=dark,fontsize=9)
a.set_title('(b) Deterministic classes',color=dark)
a=axs[2];a.axis('off');a.set_xlim(0,1);a.set_ylim(0,1)
a.annotate('',xy=(.98,.44),xytext=(.05,.44),arrowprops={'arrowstyle':'->','color':dark,'lw':1.5})
for x,l,c in [(.22,'$T$',amber),(.52,'$T+t$',green),(.83,'$L$',dark)]:
    a.plot([x,x],[.40,.48],color=c,lw=2)
    a.text(x,.34,l,ha='center',color=c,fontsize=12)
a.annotate('',xy=(.52,.62),xytext=(.22,.62),arrowprops={'arrowstyle':'<->','color':green,'lw':1.4})
a.text(.37,.69,'adaptive slack',ha='center',color=green,fontsize=9)
a.text(.22,.15,'first edge',ha='center',color=amber,fontsize=9)
a.text(.83,.15,'finite window',ha='center',color=dark,fontsize=9)
a.text(.5,-.002,'scaled deficit from domain diameter',ha='center',color=dark,fontsize=9)
a.set_title('(c) Sample-diameter shift',color=dark)
fig.subplots_adjust(left=.025,right=.98,bottom=.07,top=.88,wspace=.25)
meta={'Title':'Face staircase and adaptive threshold','Creator':'Matplotlib','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(p/'figures/face-staircase.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
