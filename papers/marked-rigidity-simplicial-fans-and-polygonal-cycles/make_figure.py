"""Generate the two geometric illustrations from explicit planar coordinates."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
dark='#183030'; teal='#006963'; rust='#a3432d'; muted='#53716e'; gray='#738382'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'wspace':0.15})
ax=axs[0]; a=np.deg2rad([7,72,151,216,282]); vs=np.array([np.cos(a),np.sin(a)]).T*np.array([1.13,0.98,1.10,1.02,1.08])[:,None]; origin=np.zeros(2)
for i in range(len(vs)):
 x,y=vs[i],vs[(i+1)%len(vs)]
 ax.add_patch(Polygon([origin,x,y],closed=True,facecolor=['#e3f2ef','#f3f8f6','#e3f2ef','#f3f8f6','#eaf5f3'][i],edgecolor='none'))
 ax.plot([0,1.15*x[0]],[0,1.15*x[1]],color=muted,lw=0.9,zorder=1)
ax.plot(*np.vstack([vs,vs[0]]).T,color=teal,lw=1.6); ax.scatter(*vs.T,s=14,color=teal,zorder=5);ax.scatter(0,0,s=16,color=dark,zorder=5);ax.text(.045,-.12,'0',fontsize=8)
A=0.65*vs[2]+0.35*vs[3]; B=0.81*vs[0]+0.19*vs[1];ax.plot([A[0],B[0]],[A[1],B[1]],color=rust,lw=2.2); ax.text(A[0]-.13,A[1]+.045,'$x$',color=rust);ax.text(B[0]+.03,B[1]+.02,'$y$',color=rust)
# The chord crosses rays at 151 and 72 degrees before reaching the final sector.
ax.set_xlim(-1.36,1.39);ax.set_ylim(-1.20,1.22);ax.set_aspect('equal');ax.axis('off');ax.set_title('Segment in a ray fan',fontsize=10,color=dark,pad=2)
ax=axs[1]
A=np.array([-1.07,-.12]);B=np.array([1.08,.12]);U=np.array([-.10,.91]);V=np.array([.50,-.63])
for apex,color in [(V,'#e1e9ee'),(U,'#d7eeea')]:
 ax.add_patch(Polygon([A,apex,B],edgecolor=teal,linewidth=1.4,facecolor=color));ax.plot([0,apex[0]],[0,apex[1]],color=muted,linestyle=':',lw=.9)
ax.plot([A[0],B[0]],[A[1],B[1]],color=rust,lw=2.1,zorder=6)
ax.scatter(*np.array([A,B,U,V]).T,s=14,color=teal,zorder=7);ax.scatter(0,0,s=17,color=dark,zorder=8);ax.text(-.09,-.16,'0',color=dark,fontsize=8)
ax.text(-1.19,-.22,'$a$',color=rust);ax.text(1.09,.15,'$b$',color=rust);ax.text(.56,-.68,'folded side',fontsize=7.8,color=muted,ha='left')
ax.set_xlim(-1.32,1.50);ax.set_ylim(-1.08,1.13);ax.set_aspect('equal');ax.axis('off');ax.set_title('Fold at a boundary mark',fontsize=10,color=dark,pad=2)
fig.subplots_adjust(left=.01,right=.99,top=.9,bottom=.01)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'A segment in a ray fan and a folded diamond','Author':'Alexander Tolmachev','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
