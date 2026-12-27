from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
A=np.array([[.09,.12],[.19,.25],[.44,.36],[.24,.15],[.16,.09]])
B=np.array([[.82,.91],[.89,.81],[.80,.78],[.91,.73],[.94,.88]])
fig,ax=plt.subplots(1,2,figsize=(6.3,2.77),layout='constrained')
blue='#245778';teal='#277c65';brown='#9f4d24';grey='#a3a6a8'
for i,a in enumerate(ax):
    a.add_patch(Rectangle((0,0),1,1,fill=False,lw=1,edgecolor='#5c6468'))
    a.add_patch(Rectangle((0,0),.24,.24,facecolor='#e4eff5',edgecolor='none',zorder=-1))
    a.add_patch(Rectangle((.74,.72),.26,.28,facecolor='#e1f1ea',edgecolor='none',zorder=-1))
    a.plot(B[:,0],B[:,1],'-',lw=1.6,color=teal)
    a.scatter(B[:,0],B[:,1],s=20,color=teal,zorder=3)
    a.scatter(A[:,0],A[:,1],s=20,color=blue,zorder=3)
    a.scatter(*A[2],s=32,color=brown,zorder=4)
    a.annotate('$z$',A[2]+[.015,-.095],color=brown)
    a.set_xlim(-.03,1.03);a.set_ylim(-.03,1.03)
    a.set_aspect('equal');a.axis('off')
    a.annotate('$\\mathbf{0}$',(-.02,-.01),ha='right',va='top')
    a.annotate('$\\mathbf{1}$',(1.02,1.01),ha='left',va='bottom')
    a.text(.08,.31,'$A$',color=blue);a.text(.82,.66,'$B$',color=teal)
ax[0].plot(A[:,0],A[:,1],'-',lw=1.7,color=blue)
ax[0].plot([A[0,0],B[0,0]],[A[0,1],B[0,1]],'--',color=grey,lw=1.2)
ax[0].set_title('Two path components',fontweight='medium')
ax[0].annotate('long bridge',xy=(.50,.56),xytext=(.10,.66),color='#586166',arrowprops=dict(arrowstyle='-',color=grey,lw=.8),ha='left')
ax[1].plot(A[:3,0],A[:3,1],'-',lw=1.7,color=blue)
ax[1].plot(A[3:,0],A[3:,1],'-',lw=1.7,color=blue)
ax[1].plot([A[2,0],A[3,0]],[A[2,1],A[3,1]],'--',lw=1,color=grey)
ax[1].plot([A[-1,0],A[0,0]],[A[-1,1],A[0,1]],'-',lw=2,color=teal)
ax[1].plot([A[2,0],B[0,0]],[A[2,1],B[0,1]],'-',lw=1.7,color=brown)
ax[1].annotate('new bridge',xy=(.60,.60),xytext=(.18,.69),color=brown,arrowprops=dict(arrowstyle='-',color=brown,lw=.8))
ax[1].set_title('Path rotation and new bridge',fontweight='medium')
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
