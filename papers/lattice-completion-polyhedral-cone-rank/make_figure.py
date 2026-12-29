"""Deterministic schematic, not an instance or computational certificate."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import numpy as np
from datetime import datetime, timezone
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,3.8))
ax.set_aspect('equal'); ax.set_xlim(-.35,7.45); ax.set_ylim(-.3,4.35); ax.axis('off')
B=(.2,.25,6.8,3.7)
ax.add_patch(Rectangle((B[0],B[1]),B[2],B[3],facecolor='#f4f4f4',edgecolor='#455a64',linewidth=1.6))
F=np.array([[.75,.65],[6.55,.65],[6.55,3.6],[.75,3.6]])
Q=np.array([[1.2,1.1],[4.2,1.0],[5.3,2.1],[4.45,3.35],[1.55,3.20],[.95,2.1]])
K=np.array([[1.6,1.45],[3.3,1.4],[3.7,2.22],[2.65,2.85],[1.55,2.45]])
ax.add_patch(Polygon(F,closed=True,facecolor='#f7fbf9',edgecolor='#29745c',linewidth=1.5))
ax.add_patch(Polygon(Q,closed=True,facecolor='#cdeade',edgecolor='#087b67',linewidth=1.8))
ax.add_patch(Polygon(K,closed=True,facecolor='#175c6c',edgecolor='#0e4150',linewidth=1.4))
# Feasible separator plane, continued as a dotted arrangement hyperplane.
a,b=Q[2],Q[3]; vec=b-a
ax.plot([*(np.array([a-.60*vec,b+.22*vec])[:,0])],[*(np.array([a-.60*vec,b+.22*vec])[:,1])],color='#087b67',ls=':',lw=1.15,zorder=3)
y=np.array([4.3,2.45]); w=F[2]; z=y+.92*(w-y)
# segment intersection x with common facet a,b
t,s=np.linalg.solve(np.column_stack((w-y,-vec)),a-y); x=y+t*(w-y)
ax.plot([y[0],w[0]],[y[1],w[1]],color='#3f5263',ls='--',linewidth=1.3,zorder=5)
# decorative codimension-two points, not incidence claims
ax.scatter([4.62,5.08],[1.42,3.12],marker='x',s=42,color='#a64c38',linewidths=1.4,zorder=6)
ax.scatter([y[0],z[0],w[0]],[y[1],z[1],w[1]],s=27,color='#263846',zorder=7)
ax.scatter([x[0]],[x[1]],s=42,facecolor='#e7733b',edgecolor='#7b351d',zorder=8)
ax.text(2.45,2.13,r'$K$',ha='center',va='center',color='white',fontsize=15)
ax.text(3.38,2.99,r'$Q(K)$',ha='center',va='center',color='#075b4d',fontsize=12)
ax.text(.87,3.67,r'$F(K)$',ha='left',va='bottom',color='#246857',fontsize=12)
ax.text(6.83,4.02,r'$B$',ha='right',va='bottom',color='#455a64',fontsize=12)
ax.text(y[0]-.05,y[1]-.16,r'$y$',ha='right',va='top',color='#263846',fontsize=12)
ax.text(x[0]+.03,x[1]-.17,r'$x$',ha='left',va='top',color='#8c351c',fontsize=12)
ax.text(z[0]+.03,z[1]-.18,r'$z$',ha='left',va='top',color='#263846',fontsize=12)
ax.text(w[0]+.08,w[1]+.04,r'$w$',ha='left',va='bottom',color='#263846',fontsize=12)
ax.annotate('exceptional points',xy=(4.62,1.42),xytext=(5.18,.88),arrowprops={'arrowstyle':'-','color':'#96503c','lw':.9},fontsize=9,color='#96503c',ha='center')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
meta={'Creator':'OpenCombGeo schematic','CreationDate':datetime(2026,12,29,tzinfo=timezone.utc),'ModDate':datetime(2026,12,29,tzinfo=timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
plt.close(fig)
