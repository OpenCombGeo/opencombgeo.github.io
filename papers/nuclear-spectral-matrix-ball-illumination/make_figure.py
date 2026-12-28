"""Illustrate the exact geometric criteria, with no numerical certificate data."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Arc, Wedge
from pathlib import Path
import datetime
p=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig, axs=plt.subplots(1,2,figsize=(8.4,3.55))
ax=axs[0]
a=np.linspace(0,1,700); b=np.sqrt(1-a*a)
ax.fill_between(a,b,1,color='#9bd6c4',alpha=.9)
ax.fill_between(-a,-b,-1,color='#9bd6c4',alpha=.9)
t=np.linspace(0,2*np.pi,800)
ax.plot(np.cos(t),np.sin(t),color='#12675a',lw=1.2,ls='--')
ax.add_patch(Rectangle((-1,-1),2,2,fill=False,lw=1,color='#555555'))
ax.axhline(0,lw=.7,color='#aaaaaa');ax.axvline(0,lw=.7,color='#aaaaaa')
ax.set_aspect('equal'); ax.set_xlim(-1.16,1.16);ax.set_ylim(-1.2,1.16)
ax.set_xticks([-1,0,1]);ax.set_yticks([-1,0,1]);ax.set_xlabel(r'$\alpha=u\cdot e$');ax.set_ylabel(r'$\beta=v\cdot f$')
ax.set_title('Nuclear rank-one directions',fontsize=11,fontweight='bold',pad=10)
ax.text(.75,.90,'yes',ha='center',va='center',color='#075044',fontsize=9,fontweight='bold')
ax.text(-.75,-.90,'yes',ha='center',va='center',color='#075044',fontsize=9,fontweight='bold')
ax.text(.02,.35,r'$\alpha^2+\beta^2=1$',ha='center',color='#12675a',fontsize=9)
ax=axs[1]
ax.add_patch(Wedge((0,0),1,-90,90,color='#d1ede4',alpha=.9))
ax.plot(np.cos(t),np.sin(t),color='#a0a0a0',lw=1)
r=np.linspace(-np.pi/2,np.pi/2,300)
ax.plot(np.cos(r),np.sin(r),lw=4,color='#12675a',solid_capstyle='butt')
ax.axvline(0,color='#cccccc',lw=.8);ax.axhline(0,color='#cccccc',lw=.8)
for phase in (0,np.pi/4,-np.pi/4):
 ax.plot(np.cos(phase),np.sin(phase),'o',ms=6,color='#12675a',mec='white',mew=.7)
ax.scatter([0,0],[1,-1],s=35,facecolors='white',edgecolors='#a73333',linewidths=1.2,zorder=6)
ax.set_aspect('equal');ax.set_xlim(-1.17,1.17);ax.set_ylim(-1.2,1.16);ax.set_xticks([-1,0,1]);ax.set_yticks([-1,0,1]);
ax.set_xlabel(r'$\mathrm{Re}\,\lambda$');ax.set_ylabel(r'$\mathrm{Im}\,\lambda$')
ax.set_title('Spectral polar directions',fontsize=11,fontweight='bold',pad=10)
ax.text(.35,.25,r'$\mathrm{Re}\,\lambda>0$',ha='center',color='#075044',fontsize=9)
fig.subplots_adjust(left=.085,right=.97,top=.89,bottom=.18,wspace=.36)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180)
