from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'serif','font.size':10,'mathtext.fontset':'stix','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.55,2.7));teal='#176c6d';ink='#273844';warm='#985b41'
def pts(t):return np.column_stack((np.cos(t),np.sin(t)))
def poly(ax,vs,**kw):ax.add_patch(Polygon(vs,closed=True,**kw))
for ax in axs:
 ax.set_aspect('equal');ax.axis('off');ax.set(xlim=(-1.19,1.19),ylim=(-1.13,1.14))
a,b=axs;t=np.arange(10)*np.pi/5;v=pts(t)
poly(a,v,facecolor='#e7efef',edgecolor=teal,lw=1.3)
poly(a,v[[0,2,5,7]],facecolor='#c2dedd',edgecolor='none',alpha=.9)
a.plot([v[5,0],v[0,0]],[v[5,1],v[0,1]],c=ink,lw=1)
a.plot([v[7,0],v[2,0]],[v[7,1],v[2,1]],c=ink,lw=1)
a.plot([0,0],[-1.04,1.04],c='#8e969c',lw=1,ls=':')
t=np.linspace(2*np.pi/5,np.pi/2,36);a.plot(.47*np.cos(t),.47*np.sin(t),c=warm,lw=1.5)
a.annotate(r'$\pi/10$',xy=(.072,.42),xytext=(.51,.49),arrowprops={'arrowstyle':'-','color':warm,'lw':.7},color=warm,fontsize=10)
a.plot(v[:,0],v[:,1],'.',ms=4,color=teal);a.set_title('Sharp order: ten vertices',fontsize=11,pad=3)
N=12;D=2*np.pi/N;t=np.arange(N)*D;e=np.where(np.arange(N)%6<3,1,-1);q=pts(t);w=pts(t+.20*D*e)
b.add_patch(Circle((0,0),1,edgecolor='#a0a9ae',fc='none',lw=.8,ls=':'));poly(b,w,facecolor='#e8f0ee',edgecolor=teal,lw=1.15,alpha=.84)
b.scatter(q[:,0],q[:,1],s=20,facecolors='white',edgecolors=ink,lw=.75,zorder=3)
for j in range(12):
 color=teal if e[j]>0 else warm
 b.scatter(w[j,0],w[j,1],c=color,s=15,zorder=4)
 if j in [1,4,7,10]:
  a0=t[j]-.045*e[j];a1=t[j]+.19*e[j];r=.83
  b.annotate('',xy=r*pts(np.array([a1]))[0],xytext=r*pts(np.array([a0]))[0],arrowprops={'arrowstyle':'->','color':color,'lw':1.2,'shrinkA':0,'shrinkB':0,'mutation_scale':9})
b.set_title('Four sliding blocks',fontsize=11,pad=3)
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.89,wspace=.25)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
