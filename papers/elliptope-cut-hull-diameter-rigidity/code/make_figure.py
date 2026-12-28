"""Illustrate the exact scalar envelope and the odd five-cycle witness."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime, timezone
from scipy.optimize import brentq
D=Path(__file__).resolve().parents[1]
C='#24608a'; A='#a4532e'; gray='#68727a'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'savefig.dpi':180,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.9,3.3),gridspec_kw={'width_ratios':[1.4,1]})
ax=axs[0]; x=np.linspace(0,np.pi,401); y=np.zeros_like(x); y[1:]=np.pi*(1-np.cos(x[1:]))**2/(4*x[1:])
t=brentq(lambda z: np.tan(z/2)-2*z,2,3.1); f=lambda z:np.pi*(1-np.cos(z))**2/(4*z)
ax.plot(x,y,color=C,lw=2); ax.axhline(1,color=gray,ls='--',lw=1)
ax.plot([t],[f(t)],'o',color=A,ms=5);ax.annotate(r'$\theta_*,\ \gamma$',xy=(t,f(t)),xytext=(2.05,.83),arrowprops={'arrowstyle':'->','color':A},color=A)
ax.set(xlim=(0,np.pi+.05),ylim=(0,1.14),xlabel=r'$\theta$',ylabel=r'$\pi(1-\cos\theta)^2/(4\theta)$')
ax.set_xticks([0,np.pi/2,np.pi],['0',r'$\pi/2$',r'$\pi$']);ax.grid(alpha=.15)
ax=axs[1]; theta=np.arange(5)*4*np.pi/5+np.pi/2; pts=np.column_stack([np.cos(theta),np.sin(theta)])
ang=np.linspace(0,2*np.pi,400);ax.plot(np.cos(ang),np.sin(ang),color=gray,lw=.8,ls='--')
for i in range(5):
 j=(i+1)%5; ax.plot(pts[[i,j],0],pts[[i,j],1],lw=1.6,color=C)
ax.scatter(pts[:,0],pts[:,1],s=28,c=A,zorder=3)
for i,(a,b) in enumerate(pts): ax.text(1.17*a,1.17*b,str(i+1),ha='center',va='center',color=gray)
ax.set_aspect('equal');ax.set(xlim=(-1.27,1.27),ylim=(-1.22,1.27));ax.axis('off');ax.set_title(r'Five-cycle Gram vectors')
fig.tight_layout(pad=1.2)
fig.savefig(D/'figures/elliptope-gap.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(D/'figure-1.png')
print(f'theta={t:.12f}, gamma={f(t):.12f}')
