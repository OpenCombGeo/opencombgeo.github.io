"""Generate the illustrative plots; no numerical evidence is used by the proof."""
from pathlib import Path
from itertools import combinations
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,
                     'axes.linewidth':.6, 'savefig.facecolor':'white'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[1.1,1.]})
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.9,wspace=.07)
ink,red,blue,grey='#253745','#9b4b42','#285365','#A7AFB2'
h=1/(2*np.sqrt(2))
verts=h*np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
blue_pts=np.array([[.5,0,0],[-.5,0,0]])
theta=np.deg2rad(22.)
proj=lambda p: np.array([p[0],p[1]*np.cos(theta)+p[2]*np.sin(theta)])
uv=np.array([proj(p) for p in verts]); bb=np.array([proj(p) for p in blue_pts])
for i,j in combinations(range(4),2):
    ax.plot(*uv[[i,j]].T, color=grey,lw=.9,zorder=1)
ax.plot(*bb.T,color=blue,lw=1.5,zorder=2)
ax.scatter(uv[:,0],uv[:,1],s=22,marker='s',edgecolors='white',linewidths=.5,color=red,zorder=5)
ax.scatter(bb[:,0],bb[:,1],s=31,edgecolors='white',linewidths=.6,color=blue,zorder=5)
for x_,t in ((uv[0],r'$r_1$'),(uv[1],r'$r_2$'),(uv[2],r'$r_3$'),(uv[3],r'$r_4$')):
    ax.annotate(t,x_,xytext=(4 if x_[0]>0 else -5,1),textcoords='offset points',ha='left' if x_[0]>0 else 'right',va='center',color=ink,fontsize=9)
le=[Line2D([],[],linestyle='None',marker='s',markersize=4,color=red,label='original vertices'),
    Line2D([],[],linestyle='None',marker='o',markersize=4,color=blue,label='paired packing')]
ax.legend(handles=le,frameon=False,loc='lower center',bbox_to_anchor=(.5,-.05),ncol=2,handlelength=.7,columnspacing=.8,fontsize=7)
ax.set(xlim=(-.70,.70),ylim=(-.57,.54),aspect='equal');ax.axis('off')
ax.set_title('(a) A sharp example',fontsize=9,color=ink,pad=1)
nrows,ncols=8,4
for i in range(nrows):
    for j in range(ncols):
        chosen=(j<3 and i//2==j)
        bx.add_patch(Rectangle((j+.025,i+.025),.95,.95,
                     lw=.45,edgecolor='#a3adb2',facecolor=blue if chosen else 'white'))
for j in range(3):
    bx.text(j+.5,-.23,str(j+1),ha='center',va='bottom',fontsize=7,color=ink)
bx.text(3.5,-.23,'other',ha='center',va='bottom',fontsize=7,color=ink)
bx.plot([4.09,4.23,4.23,4.09],[6.02,6.02,7.98,7.98],color=red,lw=1.0);bx.text(4.36,7,r'$F$',va='center',color=ink,fontsize=10)
bx.set(xlim=(-.23,4.86),ylim=(8.21,-.90));bx.set_aspect(.46);bx.axis('off')
bx.set_title('(b) Assigned coordinates',fontsize=9,color=ink,pad=1)
d=datetime(2026,12,27,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'Title':'Paired points and assigned coordinates','Author':'OpenCombGeo','CreationDate':d,'ModDate':d})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Title':'Paired points and assigned coordinates'})
