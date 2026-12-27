"""Illustrate the exact Fourier configurations of Lemma 3 for odd degree five."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out=Path(__file__).resolve().with_name('figure-1.png')
d=5
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,
                     'mathtext.fontset':'cm'})
navy='#184e65'
teal='#258b87'
gray='#a8b8bf'
fig=plt.figure(figsize=(7.1,3.35),facecolor='white')
ax1=fig.add_subplot(121)
theta=np.linspace(0,2*np.pi,400)
ax1.plot(np.cos(theta),np.sin(theta),color=gray,lw=.8)
M=d+2
a=2*np.pi*np.arange(M)/M
ax1.plot(np.r_[np.cos(a),np.cos(a[0])],np.r_[np.sin(a),np.sin(a[0])],color=navy,lw=1.1)
ax1.scatter(np.cos(a),np.sin(a),s=29,c=navy,zorder=3)
ax1.axhline(0,color='#d4dde1',lw=.6)
ax1.axvline(0,color='#d4dde1',lw=.6)
ax1.set_aspect('equal')
ax1.set(xlim=(-1.18,1.18),ylim=(-1.18,1.18))
ax1.set_xticks([]); ax1.set_yticks([])
for spine in ax1.spines.values():spine.set_visible(False)
ax1.set_title(r'Rank $2$: $7$ points',pad=8)

ax2=fig.add_subplot(122,projection='3d',proj_type='ortho')
M=2*d+2
a=2*np.pi*np.arange(M)/M
sgn=(-1.)**np.arange(M)
rad=np.sqrt(2/3)
z=sgn/np.sqrt(3); x=sgn*rad*np.cos(a); y=sgn*rad*np.sin(a)
phi=np.linspace(0,2*np.pi,160)
for sign, color in [(1,navy),(-1,teal)]:
    sel=np.where(sgn==sign)[0]
    ax2.plot(rad*np.cos(phi),rad*np.sin(phi),np.full_like(phi,sign/np.sqrt(3)),color=gray,lw=.8)
    ax2.plot(np.r_[x[sel],x[sel[0]]],np.r_[y[sel],y[sel[0]]],np.r_[z[sel],z[sel[0]]],color=color,lw=1.15)
    ax2.scatter(x[sel],y[sel],z[sel],s=26,color=color,depthshade=False)
ax2.plot([0,0],[0,0],[-1,1],color='#c4ccd0',ls='--',lw=.75)
ax2.set(xlim=(-1.05,1.05),ylim=(-1.05,1.05),zlim=(-1.05,1.05))
ax2.set_box_aspect((1,1,1))
ax2.view_init(elev=17,azim=-59)
ax2.set_axis_off()
ax2.set_title(r'Rank $3$: $12$ points',pad=8)
fig.subplots_adjust(left=.03,right=.99,top=.88,bottom=.01,wspace=.02)
fig.savefig(out,dpi=240,bbox_inches='tight',pad_inches=.05)

