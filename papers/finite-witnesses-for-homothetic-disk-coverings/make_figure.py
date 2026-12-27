"""Reproduce the two diagrams.  Geometry is illustrative; no numeric proof."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7,2.4),gridspec_kw={'wspace':.23})
ink='#213345';mid='#3e696a';grey='#a8b0af';accent='#944e2a'
for ax in axs:ax.set_aspect('equal');ax.axis('off');ax.set(xlim=(-1.36,1.36),ylim=(-1.18,1.21))
th=np.linspace(0,2*np.pi,720)
axs[0].plot(np.cos(th),np.sin(th),lw=1,c=grey,zorder=1)
origin=.36
for i in [0,2,4]:
 a=origin+2*np.pi*i/7;thick=np.linspace(a,a+2*np.pi*1.88/7,120)
 axs[0].plot(np.cos(thick),np.sin(thick),lw=3.0,c=mid,solid_capstyle='round')
angs=origin+2*np.pi*np.arange(7)/7
axs[0].scatter(np.cos(angs[:6]),np.sin(angs[:6]),c=ink,s=26,zorder=3)
axs[0].scatter(np.cos(angs[6:]),np.sin(angs[6:]),facecolors='white',s=44,edgecolors=accent,lw=1.8,zorder=3)
axs[0].annotate('missed',xy=(np.cos(angs[-1]),np.sin(angs[-1])),xytext=(1.03,-.87),ha='center',color=accent,fontsize=8,arrowprops={'arrowstyle':'-','color':accent,'lw':.75,'shrinkB':4})
def xy(v):
 r=np.exp(.020*np.cos(6*v))
 return np.column_stack((r*np.cos(v),r*np.sin(v)))
start=np.pi/6; coords=xy(start+np.arange(3)*2*np.pi/3); pts=np.vstack((coords,coords[0]))
axs[1].plot(pts[:,0],pts[:,1],ls='--',lw=1.15,c=grey)
for i,col in enumerate((mid,accent,ink)):
 z=xy(np.linspace(start+i*2*np.pi/3,start+(i+1)*2*np.pi/3,200))
 axs[1].plot(z[:,0],z[:,1],lw=2.2,c=col)
axs[1].scatter(coords[:,0],coords[:,1],color=ink,s=22,zorder=6)
for s,z in zip(('a','b','c'),coords):
 axs[1].text(*(1.13*z),s,ha='center',va='center',fontstyle='italic')
axs[1].scatter([0],[0],s=12,facecolor='white',edgecolor=ink,zorder=4)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'A finite obstruction and a critical three-arc cover'})
fig.savefig(p/'figure-1.png',dpi=215,bbox_inches='tight',pad_inches=.05)
