"""Reproducible explanatory figure, no numerical evidence used."""
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/ocg-analytic-curvature-mpl')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime, timezone
from pathlib import Path
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig=plt.figure(figsize=(8,3.05),layout='constrained')
gs=fig.add_gridspec(1,3,width_ratios=[1.15,1,1])
ax=fig.add_subplot(gs[0,0])
z=np.linspace(-1,1,501); r=(1-z**6)**.25
ax.plot(r,z,color='#24638b',lw=2);ax.plot(-r,z,color='#24638b',lw=2)
ax.axvline(1,ls='--',lw=0.8,color='#6b7280')
ax.scatter([1],[0],s=22,color='#b85b35',zorder=4)
ax.annotate('zero curvature\nat equator',(1,0),(.04,.34),arrowprops={'arrowstyle':'->','color':'#6b7280'},fontsize=9)
ax.set(xlabel='$x$',ylabel='$z$',title='Limit meridian',xlim=(-1.18,1.3),ylim=(-1.16,1.16),aspect='equal')
ax.set_xticks([-1,0,1]);ax.set_yticks([-1,0,1])
ax=fig.add_subplot(gs[0,1])
height=np.array([-.8,-.4,0,.4,.8]); xx=-.70*height**2
ax.plot(-.70*z**2,z,color='#a5a9ae',lw=1,ls=':')
ax.scatter(xx,height,s=35,c='#b85b35',zorder=4)
for i,(x,y) in enumerate(zip(xx,height)):
 lab=['$C_2^-$','$C_1^-$','$C_0$','$C_1^+$','$C_2^+$'][i]
 ax.annotate(lab,(x,y),xytext=(5,0),textcoords='offset points',va='center',fontsize=9)
ax.axhline(0,color='#c4c9cf',lw=.7);ax.axvline(0,color='#c4c9cf',lw=.7)
ax.set(xlabel='$x$ (magnified)',ylabel='$z$ (magnified)',title='Five centers',xlim=(-.64,.49),ylim=(-1,1))
ax.set_xticks([-.5,0]);ax.set_yticks([-.8,0,.8])
ax=fig.add_subplot(gs[0,2])
phi=np.linspace(.035,.12,7); bigphi=np.linspace(0,.15,150)
ax.plot(-np.cos(bigphi),np.sin(bigphi),color='#24638b',lw=1.5)
ax.scatter(-np.cos(phi),np.sin(phi),color='#24638b',s=27,zorder=3)
ax.annotate('$X_1$',(-np.cos(phi[0]),np.sin(phi[0])),xytext=(6,0),textcoords='offset points',va='center',fontsize=9)
ax.annotate('$X_n$',(-np.cos(phi[-1]),np.sin(phi[-1])),xytext=(6,0),textcoords='offset points',va='center',fontsize=9)
ax.set(xlabel='$x$ (magnified)',ylabel='$y$',title='Target arc, $z=0$',xlim=(-1.002,-.982),ylim=(0,.16))
ax.set_xticks([-1,-.99]);ax.set_yticks([0,.05,.1,.15])
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
