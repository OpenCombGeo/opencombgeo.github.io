"""Illustrate tight coordinate graphs for a three-point tropical equilateral set."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.patheffects import withStroke

out=Path(__file__).resolve().parent
# Representatives (0,0,0), (0,1,0), (0,1,1); all mutual variations are 1.
X=np.array([[0,0,0],[0,1,0],[0,1,1]],dtype=int)
assert all(np.ptp(x-y)==1 for i,x in enumerate(X) for y in X[i+1:])
# Multiply the centered representatives by 3 to keep exact integer arithmetic.
Y=3*X-X.sum(axis=0)
D=Y[:,:,None]-Y[:,None,:]
h=D.max(axis=0)
G=(D==h[None,:,:]) & (~np.eye(3,dtype=bool)[None,:,:])
S=~G.any(axis=1)
assert np.array_equal(S,np.eye(3,dtype=bool))
colors=['#287b79','#b45b34','#526b9b']
plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'ps.fonttype':42,'axes.edgecolor':'#6b7280','axes.linewidth':.8})
fig, axs=plt.subplots(1,4,figsize=(8.5,2.38),gridspec_kw={'width_ratios':[1.55,1,1,1]},layout='constrained')
ax=axs[0]; V=X[:,1:]
ax.plot(*np.vstack([V,V[0]]).T,c='#9ca3af',lw=1.4,zorder=1)
for i,(u,v) in enumerate(V):
    ax.scatter(u,v,c=colors[i],s=64,zorder=3,edgecolors='white',linewidths=.8)
    off=[(-7,-12),(9,-10),(10,8)][i]
    ax.annotate([r'$a$',r'$b$',r'$c$'][i],(u,v),xytext=off,textcoords='offset points',ha='center',color=colors[i],weight='bold',fontsize=12)
ax.set_aspect('equal'); ax.set_xlim(-.15,1.22);ax.set_ylim(-.19,1.18);ax.set_xticks([0,1]);ax.set_yticks([0,1]);ax.set_xlabel(r'$x_2-x_1$',labelpad=1);ax.set_ylabel(r'$x_3-x_1$',labelpad=1)
ax.set_title('(a) Three diameter pairs',fontsize=10)
ax.spines[['top','right']].set_visible(False)
P=np.array([[0,1],[-.87,-.5],[.87,-.5]])
for m,ax in enumerate(axs[1:]):
    for i,j in zip(*np.where(G[m])):
        start=P[i];end=P[j]
        e=FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=12,shrinkA=13,shrinkB=13,lw=1.3,color='#697783',zorder=1)
        ax.add_patch(e)
    for i,(u,v) in enumerate(P):
        active=S[m,i]
        ax.scatter(u,v,s=440,facecolor=colors[m] if active else '#f3f4f6',edgecolor=colors[m] if active else '#98a3ad',linewidth=.9,zorder=2)
        ax.text(u,v,str(i+1),ha='center',va='center',color='white' if active else '#374151',fontsize=11,zorder=3)
    ax.set_xlim(-1.25,1.25);ax.set_ylim(-.95,1.42);ax.set_aspect('equal');ax.axis('off')
    c='abc'[m];ax.set_title(rf'$G_{c}$, $S_{c}=\{{{m+1}\}}$',fontsize=11,pad=2,color=colors[m])
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
plt.close(fig)
