"""Planar examples of the axial cap body and the larger class."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon
from scipy.spatial import ConvexHull
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.3,2.85))
green='#0a595a';lite='#edf5f2';dark='#233c44';dull='#81908f';gold='#bd7627'
axs[0].add_patch(Polygon([(2**.5,0),(0,2**.5),(-2**.5,0),(0,-2**.5)],closed=True,facecolor=lite,edgecolor=green,lw=1.3))
axs[0].add_patch(Circle((0,0),1,facecolor='white',edgecolor=dull,lw=1.1));axs[0].scatter([2**.5,0,-2**.5,0],[0,2**.5,0,-2**.5],s=15,color=green,zorder=3)
axs[0].annotate(r'$\sqrt{2}\,e_1$',xy=(2**.5,0),xytext=(1.34,.59),ha='right',va='bottom',fontsize=9,arrowprops={'arrowstyle':'-','color':dull,'lw':.7});axs[0].text(.06,.68,r'$\mathbb{B}^2$',color=dark,ha='center')
pts=np.array([(sx*a,sy*b) for sx in (-1,1) for sy in (-1,1) for a,b in [(1,.9),(.9,1)]])
phi=np.linspace(0,2*np.pi,361);h=np.vstack([pts,np.c_[np.cos(phi),np.sin(phi)]])
axs[1].add_patch(Polygon(h[ConvexHull(h).vertices],closed=True,facecolor=lite,edgecolor=green,lw=1.3));axs[1].add_patch(Circle((0,0),1,facecolor='white',edgecolor=dull,lw=1.1));axs[1].plot([1,.9],[.9,1],color=gold,lw=2.4);axs[1].scatter([1,.9],[.9,1],s=19,color=gold,zorder=5);axs[1].annotate('$x$',xy=(1,.9),xytext=(1.03,.69),fontsize=10,color=dark);axs[1].annotate("$x'$",xy=(.9,1),xytext=(.67,1.10),fontsize=10,color=dark);axs[1].plot([0,1],[.9,.9],ls=':',lw=.9,color=green);axs[1].plot([1,1],[0,.9],ls=':',lw=.9,color=green);axs[1].text(.06,.68,r'$\mathbb{B}^2$',color=dark,ha='center');
for i,ax in enumerate(axs):
 ax.axhline(0,color='#9da8ae',lw=.65,zorder=0);ax.axvline(0,color='#9da8ae',lw=.65,zorder=0);ax.set_aspect('equal');ax.set(xlim=(-1.5,1.5),ylim=(-1.5,1.5));ax.axis('off');ax.text(-1.51,1.43,f'({chr(97+i)})',ha='left',va='top',fontweight='bold',color=dark)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05);plt.close(fig)
