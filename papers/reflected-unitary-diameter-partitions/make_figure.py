"""Half differences of two arcs on U(1)."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
fig,axs=plt.subplots(1,2,figsize=(8,3.35))
navy='#253b54';teal='#08786e'; rust='#a74324'
for j,ax in enumerate(axs):
 ax.set_aspect('equal');ax.set_axis_off();ax.set(xlim=(-1.12,1.8),ylim=(-1.13,1.13))
 ax.add_patch(Circle((0,0),1,fill=False,color='#abb8c0',lw=1.35))
 ax.plot([0,1],[0,0],lw=.95,color='#8d9da4',ls='--');ax.scatter([0],[0],s=13,color=navy)
 ax.text(1.11,-.06,'$1$',color=navy,fontsize=11)
 for a,b,color,letter in ([(0,37.5,navy,r'$Q$')] if j else [(-30,0,rust,'$A$'),(0,45,teal,'$B$')]):
  t=np.linspace(a,b,100)*np.pi/180.
  ax.plot(np.cos(t),np.sin(t),color=color,lw=4.2,solid_capstyle='round')
  mid=t[50];ax.text(.72*np.cos(mid),.72*np.sin(mid),letter,fontsize=15,ha='center',va='center',color=color)
  z=t[0] if a else t[-1]
  ax.plot([0,np.cos(z)],[0,np.sin(z)],lw=.85,color=color)
  ax.text(1.13*np.cos(z),1.13*np.sin(z),r'$-\pi/6$' if a else (r'$5\pi/24$' if j else r'$\pi/4$'),color=color,fontsize=12,va='center')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.02)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
