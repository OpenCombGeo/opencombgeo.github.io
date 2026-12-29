"""One step of the end-ball removal proof at p=1."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':11, 'mathtext.fontset':'stix', 'font.family':'DejaVu Sans'})
x=np.linspace(-1,2,3001)
s=1
z=s/2
u=np.sqrt(1-z*z)
def line(x):return u+.34*(x-z)
def cap(x,c):return np.sqrt(np.maximum(0,1-(x-c)**2))
def old(x):return np.minimum(line(x),np.maximum(cap(x,0),cap(x,s)))
def new(x):return np.minimum(line(x),cap(x,s))
fig,axes=plt.subplots(1,2,figsize=(8.8,2.7),gridspec_kw={'wspace':0.09})
teal='#006760';blue='#123c58';amber='#b85014'
for i,ax in enumerate(axes):
 ax.axis('off');ax.set(xlim=(-1.12,2.1),ylim=(-.24,1.42),aspect='equal')
 ax.plot([-1.08,2.05],[0,0],lw=.95,c=blue,zorder=4)
 for c in (0,1):
  xx=x[np.abs(x-c)<=1]
  ax.plot(xx,cap(xx,c),ls=(0,(3,2)),lw=1,c='#7a8e9b' if i==0 or c==1 else '#d3d9dc')
 ax.plot([-.95,1.7],line(np.array([-.95,1.7])),lw=1,ls=(0,(4,2)),c=amber)
 ax.text(1.34,line(1.34)+.05,'$L$',color=amber,ha='center',va='bottom',fontsize=13)
 ax.plot([z,z],[0,u],lw=1,c=blue,ls=(0,(2,2)),zorder=4)
 ax.scatter([z],[u],c=blue,s=16,zorder=5)
 ax.scatter([0,1] if i==0 else [1],[0,0] if i==0 else [0],c=blue,s=22,zorder=5)
 for pos,txt in ((0,'$0$'),(z,'$s/2$'),(1,'$s$')):
  ax.text(pos,-.065,txt,ha='center',va='top',color=blue,fontsize=12)
 ax.text(-1.06,1.26,['Before removal','After removal'][i],weight='bold',color=blue)
 prof=old if i==0 else new
 x0=-1 if i==0 else 0
 xx=x[x>=x0]
 ax.fill_between(xx,0,prof(xx),color='#d9efeb')
 ax.plot(xx,prof(xx),lw=1.8,color=teal,zorder=3)
 if i==0:
  xx=x[abs(x)<=z]
  ax.fill_between(xx,0,prof(xx),color='#f6d4b8')
  ax.text(0,.3,'strip',ha='center',color='#853914')
  xx=x[x<=-z]
 else:
  xx=x[(x>=0)&(x<=z)]
  ax.annotate('translated\npart', xy=(.24,.23), xytext=(-.61,.26), ha='center',va='center',color=blue,fontsize=10,arrowprops=dict(arrowstyle='->',lw=.8,color=blue))
 ax.fill_between(xx,0,old(xx-i*s),color='#91bdd6',zorder=2)
 ax.plot(xx,old(xx-i*s),lw=1.5,color=blue,zorder=5)
assert np.all(old(xx-s)<=new(xx)+1e-12)
fig.subplots_adjust(left=.01,right=.99,top=.985,bottom=.01)
for ext in ('pdf','png'):
 fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=240,bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
