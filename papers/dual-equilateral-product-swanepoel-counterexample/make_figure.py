"""Schematic only: the slab selection and reciprocal supporting planes."""
import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798416000')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pathlib import Path
D=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
fig, axs=plt.subplots(1,3,figsize=(10.5,3.55),gridspec_kw={'width_ratios':[1.08,1.15,1.08]})
blue='#125c76'; rust='#a13e37'; green='#26754e'; ink='#262626'
ax=axs[0]
sq=np.array([[-.5,-.5],[-.5,.5],[.5,.5],[.5,-.5]])
ax.add_patch(Polygon(sq,closed=True,facecolor='#f4f4f4',edgecolor='#999999',lw=1.5))
x=np.linspace(-.75,.75,300)
ax.fill_between(x,-.62-x,.62-x,color='#dcefe4',alpha=.9,clip_on=True)
ax.plot(x,.62-x,color=green,lw=1.1);ax.plot(x,-.62-x,color=green,lw=1.1)
for v in sq:
 ok=abs(v.sum())<=.62
 ax.scatter(*v,s=58 if ok else 45,color=green if ok else rust,marker='o' if ok else 'x',linewidth=2,zorder=4)
ax.annotate(r'$y$',xy=(.18,.18),xytext=(-.07,-.07),arrowprops=dict(arrowstyle='->',color=ink,lw=1.25),ha='right',va='top')
ax.text(.0,-.8,r'$|z\cdot y|\leq 1/2$',ha='center',color=green,fontsize=11,bbox=dict(facecolor='white',edgecolor='none',alpha=.90,pad=2))
ax.set(xlim=(-.77,.77),ylim=(-.90,.77),aspect='equal');ax.set_title('Retain cube vertices',fontsize=11,pad=9)
ax.axis('off')
# Ellipses show exact reciprocal support geometry for illustrative x and w_y.
a,b=1.45,.95
ang=np.linspace(0,2*np.pi,500)
for ax,polar in [(axs[1],False),(axs[2],True)]:
 aa,bb=(1/a,1/b) if polar else (a,b)
 ax.fill(aa*np.cos(ang),bb*np.sin(ang),color='#e8f2f5' if not polar else '#f7e9e7',alpha=.85)
 ax.plot(aa*np.cos(ang),bb*np.sin(ang),color=blue if not polar else rust,lw=1.8)
 ax.axhline(0,color='#cccccc',lw=.6);ax.axvline(0,color='#cccccc',lw=.6)
 for theta,color,name in [(0.51,blue,r'$u_x$' if polar else r'$x$'),(2.16,rust,r'$y$' if polar else r'$w_y$')]:
  p=np.array([aa*np.cos(theta),bb*np.sin(theta)]);n=np.array([np.cos(theta)/aa,np.sin(theta)/bb]);t=np.array([-n[1],n[0]])/np.linalg.norm(n)
  line=np.array([p-.52*t,p+.52*t]);ax.plot(line[:,0],line[:,1],linestyle='--',color=color,lw=1.15)
  ax.scatter(*p,s=31,color=color,zorder=5);ax.plot([0,p[0]],[0,p[1]],color=color,lw=.8,alpha=.75)
  off=.17*p/np.linalg.norm(p);ax.text(*(p+off),name,color=color,ha='left' if p[0]>0 else 'right',va='bottom')
 ax.set_aspect('equal');ax.axis('off')
 ax.set_xlim(-1.85,1.85) if not polar else ax.set_xlim(-1.18,1.18)
 ax.set_ylim(-1.30,1.35) if not polar else ax.set_ylim(-1.45,1.45)
 ax.set_title(r'Primal $K$' if not polar else r'Polar $K^\circ$',fontsize=11,pad=9)
fig.text(.59,.045,r'$x\cdot u_x=1$',color=blue,ha='center',fontsize=11)
fig.text(.84,.045,r'$w_y\cdot y=1$',color=rust,ha='center',fontsize=11)
fig.subplots_adjust(left=.025,right=.975,bottom=.15,top=.90,wspace=.10)
fig.savefig(D/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(D/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
