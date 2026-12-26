from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc
p = Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10, 'font.family':'DejaVu Serif', 'mathtext.fontset':'stix', 'pdf.fonttype':42, 'axes.linewidth':.6})
fig, (a,b) = plt.subplots(1,2,figsize=(6.15,2.50), gridspec_kw={'width_ratios':[1,1.15]})
teal='#006c70'; dark='#29343b'; shade='#c4e1e2'
# A meridian section of the unit normal sphere, L horizontal.
theta=np.linspace(0,2*np.pi,500)
a.plot(np.cos(theta),np.sin(theta),color=dark,lw=1)
a.axhline(0,color='#858585',lw=.7)
a.axvline(0,color='#858585',lw=.7,ls='--')
alpha=.29
for center in (np.pi/2, 3*np.pi/2):
    q=np.linspace(center-alpha,center+alpha,100)
    a.plot(np.cos(q),np.sin(q),color=teal,lw=4,solid_capstyle='round')
a.plot([np.sin(alpha)]*2,[-1.03,1.03],ls=':',color=teal,lw=.8)
a.plot([-np.sin(alpha)]*2,[-1.03,1.03],ls=':',color=teal,lw=.8)
u=np.array([np.sin(alpha),np.cos(alpha)])
a.annotate('',xy=u,xytext=(0,0),arrowprops={'arrowstyle':'->','color':dark,'lw':1.1})
a.text(.23,.61,r'$u$',color=dark)
a.annotate('',xy=(u[0],0),xytext=(0,0),arrowprops={'arrowstyle':'<->','color':teal,'lw':1})
a.text(.15,-.21,r'$|P_Lu|$',color=teal,ha='center')
a.text(1.09,.03,r'$L$',ha='left')
a.text(-.06,1.20,r'$E$',ha='right')
a.text(0,-1.34,r'Normal collar $T_L(a)$',ha='center',color=dark)
a.set(xlim=(-1.30,1.38),ylim=(-1.45,1.35),aspect='equal');a.axis('off')
# Outer parallel body of circular K, a planar schematic.
R=1;t=.43;R2=R+t
b.add_patch(Circle((0,0),R2,fc='#eff7f7',ec=teal,lw=1.2))
b.add_patch(Circle((0,0),R,fc='#f2f1e9',ec=dark,lw=1.1))
for i,phi in enumerate([1.32,1.82],1):
    uu=np.array([np.cos(phi),np.sin(phi)])
    x=R*uu;y=R2*uu
    b.annotate('',xy=y,xytext=x,arrowprops={'arrowstyle':'->','color':dark,'lw':1})
    b.plot(*x,'o',color=dark,ms=3);b.plot(*y,'o',color=teal,ms=3)
    b.add_patch(Arc((0,0),2*R2,2*R2,theta1=np.degrees(phi-.09),theta2=np.degrees(phi+.09),color=teal,lw=5,capstyle='round'))
    b.text(*(x-.22*uu+np.array([.01,.01])),r'$x_%d$'%i,ha='center',va='center',color=dark)
    b.text(*(y+.18*uu),r'$y_%d$'%i,ha='center',va='center',color=teal)
b.text(-.32,-.13,r'$K$',ha='center',color=dark)
b.text(-1.22,-.27,r'$K_t$',ha='center',color=teal)
b.text(.47,1.17,r'$t$',ha='left',va='center',color=dark)
b.text(0,-1.73,r'Disjoint lifted patches',ha='center',color=dark)
b.set(xlim=(-1.62,1.82),ylim=(-1.86,1.65),aspect='equal');b.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.14)
fixed=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':fixed,'ModDate':fixed,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
