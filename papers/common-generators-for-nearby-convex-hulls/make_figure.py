"""Draw the exact staggered planar grid and a schematic lifted binary tree."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'axes.linewidth':.8})
ink='#21383c'; teal='#00666b'; gold='#b56427'; grey='#8d989a'; pale='#d5dddd'
fig,axs=plt.subplots(1,2,figsize=(8.1,2.50),gridspec_kw={'width_ratios':[1.18,1]})
ax=axs[0]; N=4; h=1/N; x=np.arange(-N,N+1)/N; y=h*(1-x*x)
ax.plot(x,y,ls=':',lw=.8,color=grey,zorder=1)
ax.plot([-1,1],[0,0],lw=1,color=grey)
for j,col,marker in [(0,teal,'o'),(1,gold,'^')]:
 ids=[i for i in range(len(x)) if i in (0,len(x)-1) or i%2==j]
 ax.plot(x[ids],y[ids],color=col,lw=1.5,zorder=2)
 ids=[i for i in ids if i not in (0,len(x)-1)]
 ax.scatter(x[ids],y[ids],s=26,color=col,marker=marker,zorder=4,edgecolor='white',linewidth=.45)
ax.scatter([-1,1],[0,0],s=26,color=ink,marker='s',zorder=5)
ax.annotate('shared endpoints',xy=(1,0),xytext=(.11,.07),fontsize=8,color=ink,ha='center',arrowprops=dict(arrowstyle='-',lw=.7,color=grey))
ax.annotate('height gap '+r'$h^3$',xy=(0,h-h**3/2),xytext=(.15,.318),fontsize=8,color=ink,arrowprops=dict(arrowstyle='-',lw=.7,color=grey))
ax.annotate('',xy=(-.5,-.022),xytext=(-.25,-.022),arrowprops=dict(arrowstyle='<->',lw=.8,color=ink,shrinkA=0,shrinkB=0))
ax.text(-.375,-.035,r'$h$',ha='center',va='top',color=ink,fontsize=8)
ax.set(xlim=(-1.1,1.1),ylim=(-.064,.356));ax.axis('off');ax.set_title('A. Staggered vertices',color=ink,loc='left',fontsize=10,pad=1)
bx=axs[1]
def node(l,i):return ((i+.5)/(2**l),3-l)
for l in range(3):
 for i in range(2**l):
  x0,y0=node(l,i)
  for k in (0,1):
   x1,y1=node(l+1,2*i+k);bx.plot([x0,x1],[y0,y1],color=grey,lw=1,zorder=1)
for l in range(4):
 pts=np.array([node(l,i) for i in range(2**l)])
 bx.scatter(pts[:,0],pts[:,1],s=24 if l==3 else 37,marker='s' if l==3 else ('o' if l%2==0 else '^'),c=ink if l==3 else (teal if l%2==0 else gold),linewidths=.6,edgecolors='white',zorder=3)
bx.text(.5,-.44,'shared leaves',color=ink,ha='center',va='center',fontsize=8)
bx.set(xlim=(-.045,1.045),ylim=(-.7,3.55));bx.axis('off');bx.set_title('B. Alternating levels',color=ink,loc='left',fontsize=10,pad=1)
fig.subplots_adjust(left=.025,right=.986,bottom=.045,top=.88,wspace=.18)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
