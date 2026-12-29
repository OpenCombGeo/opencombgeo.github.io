"""Illustrative paired-arc embedding and the cyclic edge-length band."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle, FancyArrowPatch
import numpy as np
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(9.0,3.8),gridspec_kw={'width_ratios':[1.0,1.3]})
# A convex 18-gon with cyclic L1,...,L9,R9,...,R1 order.
n=9; names=[f'L{i}' for i in range(1,n+1)]+[f'R{i}' for i in range(n,0,-1)]
theta=np.linspace(.13,.13+2*np.pi,2*n,endpoint=False)
pos=dict(zip(names,zip(np.cos(theta),np.sin(theta))))
cols=['#6c9eac','#cf9b46','#7b9b68']
a.add_patch(plt.Circle((0,0),1,fill=False,lw=.9,ec='#aab4b7'))
for j in range(3):
 ii=np.arange(3*j,3*j+3);jj=np.array([names.index(f'R{k+1}') for k in ii]);
 for arr in [ii,jj]:
  # color each index block along its arc, avoiding the shared polygon boundary labels
  aa=np.sort(theta[arr]);a.add_patch(Arc((0,0),2.18,2.18,theta1=np.rad2deg(aa[0])-.9,theta2=np.rad2deg(aa[-1])+.9,ec=cols[j],lw=3.0,alpha=.8))
roots=['L2','L4','L8']; star=[('L2','L1'),('L2','L3'),('L4','L5'),('L4','R5'),('L8','L7'),('L8','L9')];spine=[('L2','L4'),('L4','L8')]
for u,v in star:
 a.plot(*zip(pos[u],pos[v]),color='#2a7f6d',lw=1.5,zorder=3)
for u,v in spine:a.plot(*zip(pos[u],pos[v]),color='#a56619',lw=2.2,zorder=4)
used=set(roots)|{v for _,v in star}
for name,(x,y) in pos.items():
 if name in roots:a.scatter(x,y,s=45,c='#a56619',edgecolor='white',linewidth=.6,zorder=5)
 elif name in used:a.scatter(x,y,s=29,c='#2a7f6d',edgecolor='white',linewidth=.6,zorder=5)
 else:a.scatter(x,y,s=25,facecolor='white',edgecolor='#989fa3',linewidth=.8,zorder=4)
for i,j in enumerate(roots,1):
 x,y=pos[j];a.text(1.24*x,1.24*y,f'$v_{i}$',ha='center',va='center',fontsize=11,color='#895311')
a.text(-.09,-1.34,'oppositely ordered index blocks',ha='center',va='center',fontsize=9,color='#575e62')
a.set_title('(a) Paired-arc embedding',loc='left',fontweight='bold',pad=8)
a.set(xlim=(-1.42,1.42),ylim=(-1.48,1.35),aspect='equal');a.axis('off')
# Unfold the relevant directed arc. Exact block labels, schematic sizes.
xs=[0,1.1,2.75,3.35,5.0,6.1]; labels=['$R_i^*$','$Q_i$','$H$','$A_i$','$L_i^*$']; colors=['#d0e6df','#e3edf2','#e1e2e4','#e3edf2','#d0e6df']
for j in range(5):
 x,y=xs[j],xs[j+1];b.add_patch(Rectangle((x,0.0),y-x,.62,fc=colors[j],ec='#879399',lw=1.0));b.text((x+y)/2,.31,labels[j],ha='center',va='center',fontsize=12)
root=(5.65,.62);leaf=(.42,.62);b.scatter(*root,c='#a56619',s=50,zorder=5);b.scatter(*leaf,c='#2a7f6d',s=35,zorder=5)
b.text(root[0]+.03,.82,'root',ha='left',va='bottom',fontsize=10,color='#895311');b.annotate('opposite leaf',xy=leaf,xytext=(.02,1.49),ha='left',va='center',fontsize=10,color='#226e5e',arrowprops=dict(arrowstyle='-',lw=.7,color='#226e5e',shrinkB=4))
b.add_patch(FancyArrowPatch(leaf,root,connectionstyle='arc3,rad=-.32',arrowstyle='-',lw=1.75,ec='#2a7f6d',zorder=3))
b.annotate('',xy=(5.0,-.38),xytext=(1.1,-.38),arrowprops={'arrowstyle':'<->','lw':1.2,'color':'#525d62'})
b.text(3.05,-.56,'$H+p_i$',ha='center',va='top',fontsize=12)
b.text(3.05,-1.0,'cyclic length band: $[H+p_i+1,\\ H+p_i+2B+h]$',ha='center',va='top',fontsize=10,color='#384b50')
b.text(3.05,-1.44,'unused vertices increase the arc length by at most $h$',ha='center',va='top',fontsize=9,color='#575e62')
b.set_title('(b) Unfolded forced arc',loc='left',fontweight='bold',pad=8);b.set(xlim=(-.28,6.43),ylim=(-1.72,2.1));b.axis('off')
fig.subplots_adjust(left=.025,right=.98,bottom=.045,top=.89,wspace=.10)
fig.savefig(out/'figure-1.pdf',metadata={'Title':'Paired-arc embedding and cyclic length bands','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Title':'Paired-arc embedding and cyclic length bands'})
plt.close(fig)
