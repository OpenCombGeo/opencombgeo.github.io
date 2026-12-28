"""Analytic matching and Reuleaux-arc illustration for two ternary factors."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,3.35),gridspec_kw={'width_ratios':[1.05,1]},layout='constrained')
ax=axs[0]
# Three parallel horizontal matched edges, then a vertical matching edge in the remaining column.
colors=['#2369a1','#287d65','#b45a21','#834ba0']
matched=[((0,0),(1,0)),((0,1),(1,1)),((0,2),(1,2)),((2,0),(2,1))]
for x in range(3):
    ax.plot([x,x],[0,2],color='#c4cbd0',lw=0.9,zorder=1)
for y in range(3):
    ax.plot([0,2],[y,y],color='#c4cbd0',lw=0.9,zorder=1)
for (u,v),c in zip(matched,colors):
    ax.plot([u[0],v[0]],[u[1],v[1]],color=c,lw=6,solid_capstyle='round',zorder=3)
    ax.scatter([u[0],v[0]],[u[1],v[1]],color=c,s=62,edgecolor='white',linewidth=0.7,zorder=4)
ax.scatter([2],[2],s=75,facecolors='white',edgecolors='#48515a',lw=1.5,zorder=5)
ax.set_xticks(range(3),['1','2','3'])
ax.set_yticks(range(3),['1','2','3'])
ax.set_xlabel('First coordinate label')
ax.set_ylabel('Second coordinate label')
ax.set_xlim(-.30,2.30); ax.set_ylim(-.30,2.30); ax.set_aspect('equal')
ax.tick_params(length=0)
for sp in ax.spines.values():sp.set_visible(False)
ax.set_title('Four disjoint matching edges',pad=10,fontsize=11)

ax=axs[1]
P=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
def arc(c,lo,hi,num=100):
    t=np.deg2rad(np.linspace(lo,hi,num))
    return c+np.c_[np.cos(t),np.sin(t)]
boundary=np.vstack([arc(P[2],240,300),arc(P[0],0,60),arc(P[1],120,180)])
ax.fill(boundary[:,0],boundary[:,1],color='#eef3f6',zorder=1)
ax.plot(*np.vstack([boundary,boundary[0]]).T,color='#727f87',lw=1.3,zorder=2)
a=arc(P[2],248,292)
ax.plot(a[:,0],a[:,1],color=colors[0],lw=3.0,solid_capstyle='round',zorder=4)
mid=arc(P[2],270,270,1)[0]
ax.plot([P[2,0],mid[0]],[P[2,1],mid[1]],color='#606a70',lw=1,ls='--',zorder=3)
for j,(x,y) in enumerate(P):
    ax.scatter([x],[y],s=42,color='#36424c',edgecolor='white',lw=.6,zorder=5)
    dx=[-.07,.07,0][j]; dy=[-.025,-.025,.07][j]
    ax.text(x+dx,y+dy,str(j+1),ha=['right','left','center'][j],va=['top','top','bottom'][j],fontweight='bold',color='#36424c')
ax.text(.53,.36,'1',ha='left',va='center',color='#535b61')
ax.text(.5,-.21,'varying arc',ha='center',va='top',color=colors[0],fontsize=10)
ax.set_xlim(-.24,1.24);ax.set_ylim(-.33,1.06);ax.set_aspect('equal');ax.axis('off')
ax.set_title('An opposite vertex and arc',pad=10,fontsize=11)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
