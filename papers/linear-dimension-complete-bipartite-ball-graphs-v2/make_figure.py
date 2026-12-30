"""Reproduce the explanatory spatial-coordinate section of the feasible locus."""
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
C=2.0; R=1.3; a=np.sqrt(R**2-1); T=C/R; b0=np.sqrt(T*T-1)
# The boundary equation is R sqrt(1+z²+u²)+a|z|=C.
pstar=-C*a + R*np.sqrt(C*C-1)
z=np.linspace(-pstar,pstar,1401)
q=np.sqrt(np.maximum(0,(C-a*np.abs(z))**2/R**2-1-z*z))
fig,ax=plt.subplots(figsize=(4.8,3.8))
fig.subplots_adjust(left=.085,right=.93,bottom=.065,top=.95)
ax.fill_between(z,-q,q,color='#d2e7e1',zorder=1)
ax.plot(z,q,color='#324e4c',lw=1.2); ax.plot(z,-q,color='#324e4c',lw=1.2)
ax.axhline(0,color='#899394',lw=.8); ax.axvline(0,color='#899394',lw=.8)
ax.plot(z[z>=0],q[z>=0],color='#28796e',lw=2.0,zorder=3)
p=.44*pstar; v=np.sqrt((C-a*p)**2/R**2-1-p*p)
ax.plot([0,p,pstar],[b0,v,0],linestyle='none',marker='o',ms=4,color='#183f3b',zorder=4)
ax.text(-.06,b0+.09,r'$y^+$',ha='right',va='center',fontsize=12)
ax.text(p+.075,v+.03,r'$y$',ha='left',va='bottom',fontsize=12)
ax.text(pstar+.055,-.05,r'$y^0$',ha='left',va='top',fontsize=12)
ax.text(-.12,-.45,r'$F$',fontsize=13,color='#324e4c',ha='center')
ax.text(pstar+.35,.04,r'$z$',ha='left',va='bottom',fontsize=11)
ax.text(.045,b0+.18,r'$u$',ha='left',va='bottom',fontsize=11)
ax.set_xlim(-pstar-.37,pstar+.42);ax.set_ylim(-b0-.18,b0+.3)
ax.set_aspect('equal');ax.axis('off')
date=datetime(2026,12,30,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
