"""Illustrative figure: padded midpoint balls and the exact parabola in the deletion lower bound."""
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'stix','axes.spines.top':False,'axes.spines.right':False})
teal='#12736d'; ochre='#b86538'; gray='#62727e'; blue='#345c8b'
fig, axs=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'width_ratios':[1.0,1.08]})
ax=axs[0]; ax.set_aspect('equal'); ax.axis('off'); u=np.array([0.,0.]); m=np.array([0.85,0.]); v=np.array([2.0,0.]); radii=[0.89,1.19]
for p,r,col in ((u,radii[0],teal),(v,radii[1],blue)):
 ax.add_patch(Circle(p,r,facecolor=col,alpha=.09,edgecolor='none'))
 ax.add_patch(Circle(p,r,facecolor='none',edgecolor=col,linewidth=1.25,linestyle='--'))
for j,p in enumerate([(-.45,.42),(-.50,-.40)]):
 ax.plot([u[0],p[0]],[u[1],p[1]],color=gray,lw=1.15,zorder=2);ax.scatter(*p,s=19,color=gray,zorder=4)
ax.plot([u[0],m[0]],[0,0],color=teal,lw=2.0);ax.plot([m[0],v[0]],[0,0],color=blue,lw=2.0)
ax.scatter(*u,s=38,color=teal,zorder=6);ax.scatter(*v,s=38,color=blue,zorder=6);ax.scatter(*m,s=42,facecolor='white',edgecolor='black',zorder=7,linewidth=1.4)
ax.text(u[0],-.15,r'$u$',ha='center',va='top',color=teal);ax.text(v[0],-.15,r'$v$',ha='center',va='top',color=blue);ax.text(m[0],-.15,r'$m_e$',ha='center',va='top')
ax.text(.42,.12,r'$x_u$',ha='center',color=teal); ax.text(1.43,.12,r'$x_v$',ha='center',color=blue)
ax.text(-.4,1.02,r'$B(u,x_u)$',ha='center',color=teal,fontsize=9);ax.text(2.4,1.27,r'$B(v,x_v)$',ha='center',color=blue,fontsize=9)
ax.set_xlim(-1.03,3.37);ax.set_ylim(-1.35,1.57);ax.set_title('(a) Midpoint padding',fontsize=11)
ax=axs[1]; eps=.15; f=lambda k:k-eps*(k*k-k)/2; ks=np.arange(2,14); xx=np.linspace(1.5,13.4,250); near=int(np.floor(1/eps+.5+.5))
ax.plot(xx,f(xx),color=teal,lw=1.8);ax.scatter(ks,f(ks),s=16,color=teal,zorder=5);ax.scatter([near],[f(near)],s=39,facecolor=ochre,edgecolor='white',linewidth=.75,zorder=6)
ax.axvline(1/eps+.5,color=gray,ls='--',lw=1,alpha=.8);ax.axhline(1/(2*eps)+.5,color=ochre,ls=':',lw=1.3)
ax.annotate(r'$1/(2\varepsilon)+1/2$',xy=(12.9,1/(2*eps)+.5), xytext=(12.9,1/(2*eps)+.1),ha='right',va='top',fontsize=9,color=ochre)
ax.set(xlim=(1.5,13.4),ylim=(.3,4.35),xlabel=r'$k$',ylabel='Deletion lower bound');ax.set_title(r'(b) $k-\varepsilon(k^2-k)/2$',fontsize=11);ax.set_xticks([2,4,6,8,10,12]); ax.grid(alpha=.15,zorder=0)
fig.subplots_adjust(left=.03,right=.99,top=.89,bottom=.18,wspace=.31)
base=Path(__file__).parent
fig.savefig(base/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(base/'figure-1.png',dpi=180)
