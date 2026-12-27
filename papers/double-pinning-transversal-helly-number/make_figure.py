"""Show the shared switch and, separately, the exact horizontal private-center projections in R^3."""
from pathlib import Path
from math import atan,cos,sin,tan,pi
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8,2.50),gridspec_kw={'width_ratios':[1.0,1.9]})
fig.subplots_adjust(left=.01,right=.983,bottom=.18,top=.81,wspace=.10)
cols={1:'#146b70',-1:'#a25435'}
a=axs[0]; a.set_aspect('equal');a.axis('off');a.set_xlim(-2.05,2.08);a.set_ylim(-2.10,2.10)
alpha=16*pi/180;C,S=cos(alpha),sin(alpha)
for eps,k in [(1,'A'),(-1,'B')]:
 a.add_patch(Circle((0,eps/C),1,facecolor='#f4f4f0',edgecolor='#404c52',lw=1.18));a.text(0,eps/C,k,ha='center',va='center',fontweight='bold',fontsize=11)
for sig in (1,-1):
 ls='-' if sig==1 else '--';a.plot([-2,2],[-2*sig*tan(alpha),2*sig*tan(alpha)],ls,color=cols[sig],lw=1.38)
 for eps in (1,-1):
  u=sig*eps*tan(alpha);a.plot(u*C,u*sig*S,'o',color=cols[sig],ms=3,zorder=4)
a.set_title('(a) Shared tangent pair',fontsize=10,loc='center',pad=5)
a=axs[1];a.spines[['left','right','top']].set_visible(False);a.spines['bottom'].set_color('#9ca4a7')
a.set_xlim(-.3,25.9);a.set_ylim(-.285,.285);a.set_yticks([]);a.set_xticks([0,4,8,12,16,20,24]);a.tick_params(axis='x',labelsize=8,length=2.5,color='#686f75');a.set_xlabel('first coordinate',fontsize=9,labelpad=2)
v=1/48;alpha=atan(v)/2;C,S=cos(alpha),sin(alpha)
for sig in (1,-1):
 ls='-' if sig==1 else '--';a.plot([0,25.6],[0,sig*tan(alpha)*25.6],ls,color=cols[sig],lw=1.55)
 for j in (1,2,3):
  s=8*j if sig==1 else 8*j-4;h=-sig*v*s
  cx=s*C-h*sig*S;cy=s*sig*S+h*C
  a.plot([s*C,cx],[s*sig*S,cy],color=cols[sig],lw=1,alpha=.72)
  a.plot(cx,cy,marker='o',ms=4.8,markeredgewidth=1.15,markeredgecolor=cols[sig],markerfacecolor='white',zorder=4)
  a.plot(s*C,s*sig*S,marker='o',ms=3,color=cols[sig],zorder=5)
a.set_title('(b) The six private contacts in dimension three',fontsize=10,loc='center',pad=5)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)

