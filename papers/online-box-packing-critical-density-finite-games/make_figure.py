"""A schematic of a virtual rectangle, not a packing extremum."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, ConnectionPatch
root=Path(__file__).resolve().parent
fig, (a,b) = plt.subplots(1,2,figsize=(8,3.2),gridspec_kw={'width_ratios':[1,1.3]})
ink='#263b44'; green='#178272'; pale='#d9f0e9'
def box(ax,x,y,w,h,fc,ec=ink,lw=1.2,ls='-'):
    ax.add_patch(Rectangle((x,y),w,h,facecolor=fc,edgecolor=ec,linewidth=lw,linestyle=ls))
for ax in (a,b):
    ax.set_aspect('equal'); ax.axis('off')
a.set(xlim=(-.05,1.05),ylim=(-.08,1.1))
for k in range(11):
    u=k/10
    a.plot([u,u],[0,1],color='#e0e4e6',lw=.6,zorder=0)
    a.plot([0,1],[u,u],color='#e0e4e6',lw=.6,zorder=0)
box(a,0,0,1,1,'none',lw=1.3)
box(a,.1,.1,.3,.3,'#e1e9ed')
box(a,.5,.5,.4,.4,'#e1e9ed')
box(a,.1,.6,.3,.3,pale,green,2)
box(a,.5,.1,.4,.2,'#e1e9ed')
a.text(.5,1.04,'Outer grid',ha='center',fontsize=12,color=ink)
a.text(.25,.75,'group',ha='center',va='center',fontsize=10,color=green)
b.set(xlim=(-.06,1.22),ylim=(-.08,1.1))
box(b,0,0,1,1,pale,green,1.8)
for y,h,w in [(0,.18,.88),(.18,.22,.92),(.4,.13,.84),(.53,.19,.95)]:
    box(b,0,y,w,h,'#80c5b5',green,1.0)
b.plot([0,1],[.72,.72],color=green,ls='--',lw=1.1)
b.text(.5,1.04,'Inside a virtual rectangle',ha='center',fontsize=12,color=ink)
b.text(.49,.85,'unfilled',color=green,ha='center',va='center',fontsize=10)
b.annotate('thin direction',xy=(1.08,.7),xytext=(1.08,.12),ha='center',rotation=90,color=ink,fontsize=9,arrowprops=dict(arrowstyle='->',color=ink,lw=.9))
fig.add_artist(ConnectionPatch((.4,.9),(0,1),coordsA=a.transData,coordsB=b.transData,ls=':',lw=1,color=green))
fig.add_artist(ConnectionPatch((.4,.6),(0,0),coordsA=a.transData,coordsB=b.transData,ls=':',lw=1,color=green))
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.95,wspace=.22)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},facecolor='white')
plt.close(fig)
