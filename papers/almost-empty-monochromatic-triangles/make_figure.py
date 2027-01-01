"""The two cases of the hull charging argument."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
fig,axs=plt.subplots(1,2,figsize=(8,3.8))
navy='#253b54';teal='#08786e'; rust='#a74324'
for j,ax in enumerate(axs):
 ax.set_aspect('equal');ax.set_axis_off();ax.set(xlim=(-1.34,1.34),ylim=(-1.24,1.42))
 t=np.array([90,32,-14,-56,-102,-140,-176,145] if not j else [90,50,10,-32,-70,-110,-148,-190,-230])*np.pi/180.
 P=np.stack((np.cos(t),np.sin(t)),axis=1)
 ax.add_patch(Polygon(P,closed=True,facecolor='#f4f6f7',edgecolor=navy,lw=1.3))
 if not j:
  q=np.array([.04,.74])
  ax.fill(*P[[-1,0,1]].T,color='#f7d8c8')
  ax.add_patch(Polygon([P[-1],q,P[1]],closed=True,facecolor='#ade2d8',edgecolor=teal,lw=1.4))
  ax.scatter(*q,s=31,color=navy,zorder=4)
  ax.text(.12,.77,'$q$',ha='center',color=navy,fontsize=12)
  for i,s in [(0,'$p$'),(1,'$p^+$'),(-1,'$p^-$')]:
   ax.text(*(P[i]*1.18),s,fontsize=13,ha='center',va='center',color=navy)
  ax.annotate("$T_p$",(.035,.614),(0,.22),ha="center",fontsize=13,color=teal,arrowprops=dict(arrowstyle="->",lw=1,color=teal))
 else:
  ax.plot(*P[[-1,0,1]].T,color=rust,lw=3)
  ax.plot(*P[[-2,2]].T,color=teal,lw=1.1,ls='--')
  ax.scatter(*P[[-2,2]].T,s=115,facecolors='none',edgecolors=teal,zorder=5,lw=1.4)
  ax.text(0,1.18,'Marked run',fontsize=11,color=rust,ha='center')
  ax.text(0,-.24,'Adjacent centers',fontsize=10,color=teal,ha='center')
 for i,v in enumerate(P):ax.scatter(*v,s=31,color=(rust if i==0 or (j and i in (1,len(P)-1)) else navy),zorder=4)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.02)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
