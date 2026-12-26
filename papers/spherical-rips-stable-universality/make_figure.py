from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'pdf.fonttype':42,'axes.linewidth':.8})
green='#17695c'; gold='#b17b35'; gray='#7b8587'; dark='#223c43'
fig,axs=plt.subplots(1,2,figsize=(8.1,2.4),gridspec_kw={'width_ratios':[1.08,1.3]})
fig.subplots_adjust(left=.025,right=.98,bottom=.18,top=.88,wspace=.25)
ax=axs[0]
# A local fragment of the scaled grid (shifted by 12).
path=[(-2,0),(-1,0),(0,0),(0,1),(0,2),(1,2),(2,2),(3,2),(3,1),(3,0),(4,0),(5,0)]
a=np.array(path)
ax.plot([0,3],[0,0],ls='--',color=gray,lw=1.2,zorder=1)
ax.scatter([1,2],[0,0],facecolors='white',edgecolors=gray,s=29,linewidths=.9,zorder=2)
ax.plot(a[:,0],a[:,1],color=green,lw=2.2,zorder=3)
ax.scatter(a[:,0],a[:,1],c=green,s=31,zorder=4,edgecolors='white',linewidths=.35)
ax.annotate('length 7',xy=(1.5,2),xytext=(1.5,2.65),ha='center',color=dark,arrowprops=dict(arrowstyle='-',lw=.75,color=gray))
ax.text(1.5,-.52,'length 3 removed',ha='center',color=gray,fontsize=9)
ax.text(-2.2,3.05,'(a) Length correction',ha='left',fontweight='bold',color=dark)
ax.set(xlim=(-2.45,5.45),ylim=(-.8,3.3),aspect='equal');ax.axis('off')
# A small grid path schematically and its sign-reflected cap locations.
ax=axs[1]
v=np.array([[0,0],[1,0],[2,0],[2,1],[1,1]])
scale=.31; origin=np.array([-2.28,-.38])
xy=origin+scale*v
edges=[(i,j) for i in range(len(v)) for j in range(i+1,len(v)) if np.abs(v[i]-v[j]).sum()==1]
for i,j in edges: ax.plot(*xy[[i,j]].T,color=gray,lw=1.4,zorder=1)
parity=(v.sum(axis=1)%2)==0
ax.scatter(*xy[parity].T,c=green,s=43,edgecolors='white',linewidths=.6,zorder=3)
ax.scatter(*xy[~parity].T,c=gold,s=43,edgecolors='white',linewidths=.6,zorder=3)
ax.annotate('',xy=(-.92,.1),xytext=(-1.44,.1),arrowprops=dict(arrowstyle='->',color=gray,lw=1.1))
cx=.46; cy=0; R=1.03
ax.add_patch(Circle((cx,cy),R,fill=False,ec=gray,lw=1.0))
ax.plot([cx-R,cx+R],[0,0],color='#c8cfcd',lw=.8)
ax.add_patch(Ellipse((cx,.83),.9,.27,facecolor=green,alpha=.12,edgecolor=green,lw=.8))
ax.add_patch(Ellipse((cx,-.83),.9,.27,facecolor=gold,alpha=.15,edgecolor=gold,lw=.8))
# Project pole-neighborhood points schematically; reflected odd locations have reversed horizontal offset.
xoff=(v[:,0]-1)*.24+(v[:,1]-.5)*.11
yoff=(v[:,1]-.5)*.065
s=np.column_stack([cx+np.where(parity,xoff,-xoff),np.where(parity,.83+yoff,-.83-yoff)])
for i,j in edges:
    ax.plot(*s[[i,j]].T,color=gray,lw=.75,alpha=.8,ls='--',zorder=1)
ax.scatter(*s[parity].T,c=green,s=33,edgecolors='white',linewidths=.6,zorder=3)
ax.scatter(*s[~parity].T,c=gold,s=33,edgecolors='white',linewidths=.6,zorder=3)
ax.text(cx+1.16,.85,'even',color=green,fontsize=9,va='center')
ax.text(cx+1.16,-.85,'odd',color=gold,fontsize=9,va='center')
ax.text(-2.45,1.38,'(b) Antipodal reflection',ha='left',fontweight='bold',color=dark)
ax.text(-1.96,-.73,'grid',ha='center',fontsize=9,color=dark)
ax.set(xlim=(-2.55,2.12),ylim=(-1.28,1.65),aspect='equal');ax.axis('off')
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Grid subdivision and antipodal reflection','Author':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
