from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif','pdf.fonttype':42})
a,b,c,d=.78,.20,.25,.73
A=np.array([0,a]); B=np.array([1,b]); C=np.array([c,0]); D=np.array([d,1])
P=np.array([A,C,B,D])
def frame(h):
 l=c*(1-h/a);r=c+(1-c)*h/b
 return l,r,a+(1-a)*l/d,b+(1-b)*(1-r)/(1-d)
def dif(h):
 _,_,ll,rr=frame(h);return ll-rr
h=b*(-dif(0))/(dif(b)-dif(0))
l,r,z,w=frame(h);assert abs(z-w)<1e-12
J=np.array([[l,h],[r,h],[r,z],[l,z]]);m=J.mean(axis=0)
J0=m+(J-m)/(r-l+z-h);alpha=.61
Q=alpha*J0+(1-alpha)*np.array([A,B,B,A])
fig,axs=plt.subplots(1,2,figsize=(6.15,2.52),layout='constrained')
for ax in axs:
 ax.set_aspect('equal');ax.set(xlim=(-.11,1.10),ylim=(-.085,1.09));ax.axis('off')
 ax.add_patch(Polygon([(0,0),(1,0),(1,1),(0,1)],closed=True,fill=False,edgecolor='#a4a9b0',linestyle=(0,(2,3)),linewidth=.8))
 ax.add_patch(Polygon(P,closed=True,facecolor='#f4f4f1',edgecolor='#535b62',linewidth=1.2))
 for k,(x,y),dx,dy in [('A',A,-.077,.018),('B',B,.026,-.036),('C',C,-.032,-.078),('D',D,.007,.031)]:
  ax.scatter(x,y,s=10,color='#434d56',zorder=4);ax.text(x+dx,y+dy,'$'+k+'$',fontsize=9,color='#3f474d')
axs[0].add_patch(Polygon(J,closed=True,facecolor='#d9eae3',edgecolor='#245f57',linewidth=1.6))
axs[0].plot(*J.T,'o',color='#245f57',markersize=3)
axs[0].text(*m,'$J$',ha='center',va='center',color='#265d54',fontsize=12)
axs[1].add_patch(Polygon(J0,closed=True,fill=False,edgecolor='#8c949d',linestyle='--',linewidth=.9))
axs[1].plot([A[0],B[0]],[A[1],B[1]],linestyle=(0,(3,3)),color='#a6603c',linewidth=1)
axs[1].add_patch(Polygon(Q,closed=True,facecolor='#d9eae3',edgecolor='#245f57',alpha=.9,linewidth=1.6))
axs[1].plot(*Q.T,'o',color='#245f57',markersize=3)
axs[0].set_title('Four contacts',fontsize=10,pad=-2);axs[1].set_title('Prescribed increments',fontsize=10,pad=-2)
for ext in ('png','pdf'):fig.savefig(p/('figure-1.'+ext),dpi=220,facecolor='white')
