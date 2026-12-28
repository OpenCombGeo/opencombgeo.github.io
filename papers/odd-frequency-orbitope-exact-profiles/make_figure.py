#!/usr/bin/env python3
"""Illustrate the exact D=3 distance and phase-arc construction."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timezone
from pathlib import Path
out=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(7.5,2.7),gridspec_kw={'width_ratios':[1.4,1]})
D=3
u=np.linspace(0,np.pi,401)
v=2*np.sin(np.minimum(D*u,np.pi)/2)
a.plot(u,v,color='#176c7a',lw=2.4)
a.axvline(np.pi/D,color='#666',ls='--',lw=.8)
a.fill_between(u,v,alpha=.09,color='#176c7a')
a.set(xlim=(0,np.pi),ylim=(0,2.18),xlabel=r'Shorter phase distance $\delta$',ylabel=r'$\|g(t)-g(s)\|_K$')
a.set_xticks([0,np.pi/3,2*np.pi/3,np.pi],['0',r'$\pi/3$',r'$2\pi/3$',r'$\pi$'])
a.set_yticks([0,1,2])
a.text(1.47,1.82,'saturation',color='#176c7a')
a.text(.07,1.8,r'$D=3$',color='#333')
b.axis('off'); b.set_aspect('equal')
x=np.linspace(0,2*np.pi,501)
b.plot(np.cos(x),np.sin(x),color='#777',lw=1,alpha=.8)
colors=['#067a85','#5977be','#bf7a27','#9b4977','#339269','#ae6859','#6769a1']
phases=np.arange(7)*2*np.pi/7
for i,s in enumerate(phases):
    R=1.09+.09*(i%2)
    arc=np.linspace(s-np.pi/6,s+np.pi/6,81)
    col=colors[i]
    b.plot(R*np.cos(arc),R*np.sin(arc),color=col,lw=3)
    b.scatter([R*np.cos(arc[0]),R*np.cos(arc[-1])],[R*np.sin(arc[0]),R*np.sin(arc[-1])],s=22,facecolor='white',edgecolor=col,zorder=4)
    b.plot([np.cos(s),R*np.cos(s)],[np.sin(s),R*np.sin(s)],color=col,lw=.8,alpha=.8)
    b.scatter([np.cos(s)],[np.sin(s)],s=20,color=col,zorder=5)
b.text(0,.14,r'$N=7$',ha='center',va='center',fontsize=12)
b.text(0,-.17,r'open arcs $\pi/3$',ha='center',va='center')
b.set(xlim=(-1.36,1.36),ylim=(-1.36,1.36))
fig.subplots_adjust(left=.1,bottom=.2,right=.99,top=.95,wspace=.27)
dt=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':dt,'ModDate':dt})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
