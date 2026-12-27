"""Orthographic projection of a rotating pair of directions; purely illustrative."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
here=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(7.4,2.7))
h=.48
th=np.pi/3
turn=np.linspace(0,2*np.pi,401)
for ax,t,label in zip(axes,[-th/2,np.pi/2-th/2],['A gap contracts','A gap expands']):
    ax.plot(np.cos(turn),h*np.sin(turn),color='#4f6664',lw=1.2)
    a=np.array([np.cos(t),h*np.sin(t)]);b=np.array([np.cos(t+th),h*np.sin(t+th)])
    aa=math.atan2(a[1],a[0]);bb=math.atan2(b[1],b[0]);gap=(bb-aa)%(2*np.pi)
    arc=np.linspace(aa,aa+gap,100)
    ax.add_patch(Polygon(np.vstack(([0.,0.],np.c_[.29*np.cos(arc),.29*np.sin(arc)])),closed=True,color='#bee2db'))
    for v in [a,b]:
        ax.plot([0,v[0]],[0,v[1]],color='#075954',lw=1.9);ax.plot(*v,'o',color='#075954',ms=4)
    ax.plot(0,0,'o',color='#263f3e',ms=2.7)
    ax.set_aspect('equal');ax.set(xlim=(-1.08,1.08),ylim=(-.72,.72));ax.axis('off')
    ax.set_title(label,fontsize=11,color='#193a37',pad=2)
    ax.text(0,-.66,f'Original 60°   ·   projected {np.degrees(gap):.1f}°',ha='center',va='center',fontsize=9,color='#233f3d')
fig.subplots_adjust(left=.025,right=.975,bottom=.045,top=.9,wspace=.16)
fig.savefig(here/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(here/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.06)
