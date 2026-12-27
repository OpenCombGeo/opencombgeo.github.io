"""Reproduce the two-panel Euclidean illustration of the general block/sector construction."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from itertools import combinations
plt.rcParams.update({'font.size':10,'mathtext.fontset':'cm','font.family':'DejaVu Serif'})
fig,axs=plt.subplots(1,2,figsize=(8,3.55),gridspec_kw={'width_ratios':[1,1.3]})
ax=axs[0]
b=8
# Integer boundary and a finite triangular-lattice block connected at (1,2) to (0,2).
grid=np.array([(i,j) for i in range(b+1) for j in range(b+1) if i in (0,b) or j in (0,b)],float)
mob=[]
j=0
while 2+j*np.sqrt(3)/2<=b-2+1e-10:
 y=2+j*np.sqrt(3)/2; x=1+(j%2)*.5
 while x<=b-1+1e-10:
  mob.append((x,y));x+=1
 j+=1
mob=np.array(mob,float)
allp=np.concatenate([grid,mob])
for p,q in combinations(allp,2):
 if np.isclose(np.linalg.norm(p-q),1,atol=1e-10):
  ax.plot([p[0],q[0]],[p[1],q[1]],color='#9dafb6',lw=.8,zorder=1)
ax.scatter(grid[:,0],grid[:,1],s=15,color='#374e5c',zorder=3)
ax.scatter(mob[:,0],mob[:,1],s=17,color='#14826e',zorder=4)
ax.plot([0,1],[2,2],color='#14826e',lw=2,zorder=5)
ax.plot([0,0],[2,6],color='#14826e',lw=3,alpha=.7,zorder=2)
ax.annotate('$-u$',xy=(1.1,7.15),xytext=(4.5,7.15),color='#374e5c',va='center',ha='center',arrowprops={'arrowstyle':'->','color':'#374e5c','lw':1.7})
ax.text(-.4,4,'fixed wall',rotation=90,color='#14826e',ha='right',va='center',fontsize=8)
ax.set_xlim(-1,8.35);ax.set_ylim(-.35,8.35);ax.set_aspect('equal');ax.axis('off')
ax=axs[1]
# A planar sector shown at schematic scale; select unit grid cells wholly inside its wedge.
th=np.pi/6
s=10
t=np.linspace(-th,th,200)
ax.plot(s*np.cos(t),s*np.sin(t),color='#8b9ca4',ls='--',lw=1.1)
for a in (-th,th):
 ax.plot([0,s*np.cos(a)],[0,s*np.sin(a)],color='#627d8b',lw=1.2)
for i in range(3,10):
 for j in range(-5,5):
  corners=np.array([[i,j],[i+1,j],[i,j+1],[i+1,j+1]],float)
  if np.max(np.abs(corners[:,1])-corners[:,0]*np.tan(th))<=-.08 and np.max(np.linalg.norm(corners,axis=1))<=s:
   ax.add_patch(Rectangle((i,j),1,1,fc='#e8f1ef',ec='#83979a',lw=.7))
ax.plot([0,3],[0,0],color='#374e5c',lw=1.8,ls=':')
ax.plot([3,8,8],[0,0,2],color='#14826e',lw=2.3,zorder=4)
points=np.array([(x,0) for x in np.linspace(3,8,26)]+[(8,y) for y in np.linspace(.2,2,10)])
ax.scatter(points[:,0],points[:,1],s=7,color='#14826e',zorder=5)
ax.scatter([0,3,8],[0,0,2],s=24,color='#374e5c',zorder=6)
ax.text(-.12,-.37,'$0$',ha='center')
ax.text(3,-.48,'$a_i$',ha='center',color='#374e5c')
ax.text(8.15,2.1,'$q$',ha='left',color='#14826e')
ax.text(8.9,4.35,'$C_i$',color='#374e5c')
ax.set_xlim(-.35,10.15);ax.set_ylim(-5.1,5.1);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.08)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
