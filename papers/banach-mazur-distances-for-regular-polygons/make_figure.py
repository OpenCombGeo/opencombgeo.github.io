from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'serif','font.size':10,'mathtext.fontset':'stix','pdf.fonttype':42})
n=10;s=np.pi/n;S,c=np.sin(s),np.cos(s);gamma=S/(2+S);scale=(2+S)/np.sqrt(2*(1+S))
t=np.arange(n)*2*s;P=np.column_stack([np.cos(t),np.sin(t)]);e=np.array([1.,0.]);f=np.array([-S,c])
fig,axs=plt.subplots(1,2,figsize=(6.55,2.52));teal='#176c6d';ink='#273844';warm='#985b41'
for i,(ax,u,v,title) in enumerate(zip(axs,[e,e+gamma*f],[np.array([0.,c]),f+gamma*e],['Axial rhombus','Balanced rectangle'])):
 Q=np.array([u,v,-u,-v]);ax.set_aspect('equal');ax.axis('off');ax.set(xlim=(-1.5,1.5),ylim=(-1.45,1.45))
 ax.add_patch(Polygon(P,closed=True,facecolor='#e0eeed',edgecolor=ink,lw=1.0))
 ax.add_patch(Polygon(Q,closed=True,facecolor='#c4ddda',edgecolor=teal,lw=1.6))
 ax.add_patch(Polygon(scale*Q,closed=True,fill=False,edgecolor=warm,lw=1.2,ls=(0,(3,2))))
 ax.scatter(Q[:,0],Q[:,1],s=9,c=teal,zorder=6)
 ax.set_title(title,fontsize=11,pad=1)
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.9,wspace=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
