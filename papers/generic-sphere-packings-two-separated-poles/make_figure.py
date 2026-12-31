"""Equilateral spherical triple and the coplanar five-bar mechanism."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig,(left,right)=plt.subplots(1,2,figsize=(7.1,3.55))
fig.subplots_adjust(left=.02,right=.98,top=.98,bottom=.02,wspace=.02)
blue='#24638c'; red='#b6472f'; dark='#222222'; gray='#7c8590'
# Orthographic view: x and y contribute to the projected horizontal axis.
proj=np.array([[.8,-.6,0.],[0.,0.,1.]])
ui=np.array([-.6,0.,.8]); uj=np.array([.6,0.,.8])
uk=np.array([0.,np.sqrt(1-.35**2),.35])
left.add_patch(Circle((0,0),1,facecolor='#f4f8fc',edgecolor='#a9b8c5',lw=1))
t=np.linspace(-np.pi,np.pi,401)
left.plot(.8*np.sin(t),np.cos(t),ls=':',lw=1.3,color=gray)
left.annotate('',xy=(0,1.21),xytext=(0,-1.15),arrowprops=dict(arrowstyle='->',lw=1.2,color=dark))
left.text(.065,1.105,'$e_3$',size=13)
for a,b,c in [(ui,uk,blue),(uk,uj,blue),(ui,uj,red)]:
    path=np.linspace(a,b,151)
    path=path/np.linalg.norm(path,axis=1)[:,None]
    left.plot(*(proj@path.T),lw=2.5,color=c)
for u,t,dx,dy in [(ui,'i',-.21,.035),(uj,'j',.045,.04),(uk,'k',-.26,-.08)]:
    x,y=proj@u
    left.plot(x,y,'o',ms=6,color=dark)
    left.text(x+dx,y+dy,'$u_'+t+'$',size=13)
left.text(0,-1.315,'Spherical representation',size=11,ha='center',color=dark)
# Schematic planar framework; contact lengths deliberately not to scale.
pts={'a':(0,-.96),'b':(0,.96),'i':(-.56,0),'j':(.56,0)}
right.plot([0,0],[-1.11,1.13],ls='--',lw=1.2,color=gray)
for a,b in [('a','i'),('a','j'),('b','i'),('b','j'),('i','j')]:
    right.plot(*zip(pts[a],pts[b]),color=red if a=='i' else blue,lw=2.3)
for t,(x,y) in pts.items():
    right.plot(x,y,'o',ms=6,color=dark)
    right.text(x+(-.15 if t=='i' else .08),y-.04,'$'+t+'$',size=14)
right.annotate('',xy=(.90,.96),xytext=(.90,-.96),arrowprops=dict(arrowstyle='<->',lw=1.2,color=gray))
for y in [-.96,.96]:
    right.plot([.24,.96],[y,y],ls=':',lw=1,color=gray)
right.text(.96,-.045,'$L$',size=13)
right.text(0,-1.315,'Centers in the edge plane',size=11,ha='center',color=dark)
for ax in (left,right):
    ax.set(aspect='equal',xlim=(-1.28,1.28),ylim=(-1.39,1.28))
    ax.axis('off')
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
