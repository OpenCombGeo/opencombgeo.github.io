from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
f,ax=plt.subplots(1,2,figsize=(8,2.8),gridspec_kw={'wspace':.27})
for a in ax:
 a.set_xlim(0,1);a.set_ylim(0,1);a.axis('off')
a=ax[0]; a.set_title('Pencil and an earlier copy',fontsize=11,color='#174c5b')
e=np.array([.12,.12]); slopes=np.array([[.83,.24],[.79,.49],[.68,.74],[.44,.89]])
for j,p0 in enumerate(slopes):
 a.plot([e[0],p0[0]],[e[1],p0[1]],color='#9aa8ad',lw=1.2)
 hit=e+.72*(p0-e)
 a.scatter(*hit,s=38,color='#9c5636',zorder=3)
 a.text(hit[0]+.05,hit[1]+.025,rf'$R(s_{j+1})$',fontsize=9,color='#9c5636')
a.scatter(*e,s=35,color='#174c5b');a.text(.02,.045,r'$\langle e\rangle$',fontsize=11,color='#174c5b')
a=ax[1];a.set_title('Avoid the coefficient curves',fontsize=11,color='#174c5b')
theta=np.linspace(0,2*np.pi,250)
a.plot(.35+.23*np.cos(theta),.38+.18*np.sin(theta),color='#9c5636',lw=1.6)
a.plot(.62+.19*np.cos(theta),.46+.22*np.sin(theta),color='#9c5636',lw=1.6,ls='--')
for t in np.linspace(0,2*np.pi,7,endpoint=False):
 a.scatter(.35+.23*np.cos(t),.38+.18*np.sin(t),s=14,color='#9c5636')
for t in np.linspace(.3,2*np.pi+.3,6,endpoint=False):
 a.scatter(.62+.19*np.cos(t),.46+.22*np.sin(t),s=14,color='#9c5636')
a.plot([.07,.93],[.83,.76],lw=2,color='#174c5b')
a.text(.52,.89,r'$\mathrm{PG}(A)$',fontsize=11,color='#174c5b')
a.text(.50,.07,'no rational intersection',ha='center',fontsize=10,color='#53666e')
f.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
f.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
