"""Reproducible schematic for the exact maximum-norm counts."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from itertools import product,combinations
from matplotlib.lines import Line2D
import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.0,2.7),gridspec_kw={'width_ratios':[1,1.34]})
ax=axs[0]
colors=['#206a88','#b4513e','#7464a3','#49865f']
patterns=list(product((0,1),repeat=2))
proj=lambda x:np.array([x[0]+0.43*x[1],x[2]+0.29*x[1]])
verts=list(product((0,1),repeat=3))
for v,w in combinations(verts,2):
 if sum(i!=j for i,j in zip(v,w))==1:
  u,z=proj(v),proj(w)
  ax.plot([u[0],z[0]],[u[1],z[1]],color='#b7b7b7',lw=0.85,zorder=1)
for j,(x,y) in enumerate(patterns):
 ts=[0,.29,.61,1]
 points=np.array([proj((x,y,t)) for t in ts])
 ax.plot(points[:,0],points[:,1],lw=2.3,color=colors[j],zorder=2)
 ax.scatter(points[:,0],points[:,1],c=colors[j],s=22,zorder=3,edgecolor='white',linewidth=.45)
ax.set_xlim(-.15,1.58);ax.set_ylim(-.12,1.44);ax.set_aspect('equal');ax.axis('off');ax.set_title('(a) Diameter construction',fontsize=11)
ax=axs[1]
# Use epsilon=.22 and two pairs, so every cross difference <=1.
sets=[[.04,.17,1.04,1.17],[.24,.39,.66,.94],[.30,.48,.73,.89],[.28,.53,.80,.99]]
for j,ts in enumerate(sets):
 y=3-j
 ax.hlines(y,-.03,1.21,lw=.9,color=colors[j],alpha=.45,zorder=1)
 ax.scatter(ts,[y]*len(ts),color=colors[j],s=25,zorder=3,edgecolor='white',linewidth=.45)
for a,b,h in [(0.04,1.04,0.24),(0.17,1.17,0.50)]:
 xx=np.linspace(a,b,100)
 yy=3+4*h*(xx-a)*(b-xx)/(b-a)**2
 ax.plot(xx,yy,color=colors[0],lw=1.2,zorder=2)
ax.axvspan(.22,1,alpha=.07,color='#666666',zorder=0)
ax.set_xlim(-.05,1.24);ax.set_ylim(-.35,3.65)
ax.set_yticks([0,1,2,3],['11','10','01','00'])
ax.set_xticks([0,.22,1],[r'$0$',r'$\varepsilon$',r'$1$'])
ax.set_xlabel('Varying coordinate');ax.set_ylabel('Transverse pattern')
ax.set_title('(b) Unit-distance construction',fontsize=11)
ax.spines[['left','bottom']].set_color('#777777')
fig.tight_layout(pad=.5,w_pad=2.3)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None,'Creator':'OpenCombGeo figure script'},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo figure script'})
