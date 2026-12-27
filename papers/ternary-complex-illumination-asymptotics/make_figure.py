"""Illustrate phase gaps and the two-coordinate supporting lens."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle
from pathlib import Path
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8.5,3.8),gridspec_kw={'width_ratios':[1,1.36]})
teal='#236774'; orange='#b36b37'; gray='#7c8b91'; dark='#25333a'
ax=axs[0]
phi=np.linspace(0,2*np.pi,6,endpoint=False)
ax.plot(np.cos(np.linspace(0,2*np.pi,400)),np.sin(np.linspace(0,2*np.pi,400)),color=gray,lw=1.4)
arc=np.linspace(.13,2*np.pi/6-.13,100)
ax.plot(np.cos(arc),np.sin(arc),color=orange,lw=3)
ax.scatter(np.cos(phi),np.sin(phi),color=teal,s=27,zorder=3)
for j,t in enumerate(phi):
    ax.text(1.19*np.cos(t),1.19*np.sin(t),str(j),ha='center',va='center',fontsize=10,color=dark)
ax.annotate(r'gap $g$',xy=(np.cos(np.pi/6),np.sin(np.pi/6)),xytext=(.15,.85),
            fontsize=10,color=orange,arrowprops=dict(arrowstyle='->',color=orange,lw=1))
ax.text(0,-.1,r'$\mathbb{R}/a\mathbb{Z}$',ha='center',fontsize=13,color=dark)
ax.text(0,-.31,r'$a=2\pi/3$',ha='center',fontsize=10,color=gray)
ax.set(xlim=(-1.42,1.43),ylim=(-1.37,1.37),aspect='equal');ax.axis('off')
ax=axs[1]
R=1/np.sqrt(3);h=1/(2*np.sqrt(3));t=np.linspace(np.pi/6,5*np.pi/6,300)
x=.5+R*np.cos(t);y=-h+R*np.sin(t)
ax.fill(np.r_[x,x[::-1]],np.r_[y,-y[::-1]],color='#d9e7e8',alpha=.8)
ax.plot(x,y,color=teal,lw=2);ax.plot(x,-y,color=gray,lw=1.4)
ax.plot([0,1],[0,0],color=dark,lw=1.2)
z=np.array([.59,.48]);c=np.array([.5,-h])
ax.plot([z[0],0],[z[1],0],ls='--',color=gray,lw=1)
ax.plot([z[0],1],[z[1],0],ls='--',color=gray,lw=1)
ax.plot([c[0],z[0]],[c[1],z[1]],color=orange,lw=1,ls=':')
ax.scatter([0,1,c[0],z[0]],[0,0,c[1],z[1]],color=[dark,dark,orange,orange],s=[20,20,20,25],zorder=4)
ax.text(-.04,-.05,'0',fontsize=10,ha='right');ax.text(1.03,-.05,'1',fontsize=10,ha='left')
ax.text(c[0]-.03,c[1]-.07,r'$c_0$',fontsize=10,ha='right',color=orange)
ax.text(z[0]+.06,z[1]+.015,r'$z$',fontsize=11,color=orange)
p0=np.arctan2(-z[1],-z[0]);p1=np.arctan2(-z[1],1-z[0]);angs=np.linspace(p0,p1,60)
ax.plot(z[0]+.15*np.cos(angs),z[1]+.15*np.sin(angs),color=orange,lw=1.4)
ax.text(z[0]-.015,z[1]-.22,r'$a-g$',fontsize=10,color=orange,ha='center')
ax.text(.42,-.08,r'$L$',fontsize=13,color=teal)
ax.set(xlim=(-.19,1.19),ylim=(-.53,.65),aspect='equal');ax.axis('off')
fig.tight_layout(pad=.4)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
