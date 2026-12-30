"""Reproduce the exact-example schematic and its analytic support curve."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
alpha=np.pi/12; radius=.9
axes=np.arange(4)*np.pi/2
v0=np.array([1.,1.])/np.sqrt(2)
angles=np.concatenate([a+np.linspace(-alpha,alpha,181) for a in axes])
points=np.vstack((np.c_[np.cos(angles),np.sin(angles)],radius*v0,-radius*v0))

def hull(P):
    S=sorted(set(map(tuple,P)))
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def chain(seq):
        C=[]
        for p in seq:
            while len(C)>1 and cross(C[-2],C[-1],p)<=0:C.pop()
            C.append(p)
        return C
    return np.array(chain(S)[:-1]+chain(reversed(S))[:-1])

fig,(left,right)=plt.subplots(1,2,figsize=(8.0,3.8),layout='constrained')
t=np.linspace(0,2*np.pi,1000); left.plot(np.cos(t),np.sin(t),'--',color='#9aa5b1',lw=1,label='Enclosing disk')
H=hull(points);left.fill(H[:,0],H[:,1],color='#e7eef1',ec='#4c6676',lw=1.2)
for k,a in enumerate(axes):
    q=np.linspace(a-alpha,a+alpha,181)
    left.plot(np.cos(q),np.sin(q),color='#28749a',lw=2.8,label='Contact arcs' if k==0 else None)
left.scatter([radius*v0[0],-radius*v0[0]],[radius*v0[1],-radius*v0[1]],s=45,color='#c87944',zorder=4,label='Interior points')
left.plot([0,v0[0]],[0,v0[1]],color='#a05e32',lw=1,ls=':')
left.annotate(r'$rv_0$',radius*v0,xytext=(7,-14),textcoords='offset points',color='#8c4c2b')
left.set(xlim=(-1.12,1.18),ylim=(-1.17,1.08),aspect='equal',title='Convex body and contact arcs')
left.axis('off')

t=np.linspace(0,np.pi,1801)
# exact spherical-cap support: cos of angular distance to nearest cap.
difference=np.abs(np.angle(np.exp(1j*(t[:,None]-axes[None,:]))))
cap=np.cos(np.maximum(0,difference.min(axis=1)-alpha))
bump=radius*np.abs(np.cos(t-np.pi/4))
support=np.maximum(cap,bump)
right.plot(t/np.pi,support,color='#284c60',lw=2,label=r'$h_{K_V}$')
right.plot(t/np.pi,cap,ls='--',lw=1,color='#7e9cad',label='Contact arcs only')
right.scatter([.25],[radius],s=45,color='#c87944',zorder=4)
right.annotate(r'Local peak $9/10$',(.25,radius),xytext=(.38,.865),arrowprops={'arrowstyle':'->','color':'#8c4c2b'},color='#8c4c2b')
right.set(xlim=(0,1),ylim=(.83,1.015),xlabel='Angle θ/π',ylabel='Support',title='A local maximum below one')
right.set_xticks([0,.25,.5,.75,1]);right.grid(alpha=.22);right.legend(loc='lower left',frameon=False,fontsize=8)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180)

# Three-dimensional base contact set (e_1 is the vertical coordinate).
q=1/np.sqrt(3);s=np.sqrt(2/3);beta=0.15
fig=plt.figure(figsize=(8,3.8));fig.subplots_adjust(left=.06,right=.97,bottom=.15,top=.88,wspace=.31)
left=fig.add_subplot(121,projection='3d');right=fig.add_subplot(122)
az=np.linspace(0,2*np.pi,73);pol=np.linspace(0,np.pi,37)
xx=np.outer(np.cos(az),np.sin(pol)); yy=np.outer(np.sin(az),np.sin(pol)); zz=np.outer(np.ones_like(az),np.cos(pol))
left.plot_wireframe(xx,yy,zz,rstride=6,cstride=6,color='#aeb8bf',lw=.34,alpha=.34)
phi=np.linspace(0,2*np.pi,121)
for sign in [-1,1]:
    left.plot(s*np.cos(phi),s*np.sin(phi),sign*q,color='#87929a',ls='--',lw=1)
    for k in range(4):
        p=np.array([s*np.cos(k*np.pi/2),s*np.sin(k*np.pi/2),sign*q])
        b1=np.array([-np.sin(k*np.pi/2),np.cos(k*np.pi/2),0.])
        b2=np.cross(p,b1)
        rr=np.linspace(0,beta,31);aa=np.linspace(0,2*np.pi,91)
        mesh=np.cos(rr[:,None,None])*p+np.sin(rr[:,None,None])*(np.cos(aa[None,:,None])*b1+np.sin(aa[None,:,None])*b2)
        mesh[abs(mesh[:,:,2])>q+1e-12]=np.nan
        left.plot_surface(mesh[:,:,0],mesh[:,:,1],mesh[:,:,2],color='#28749a',alpha=.95,linewidth=0,antialiased=True)
        left.scatter(*p,s=10,color='#284c60')
left.plot(np.cos(phi),np.sin(phi),0*phi,color='#c87944',lw=1.5)
left.set(xlim=(-1,1),ylim=(-1,1),zlim=(-1,1),xlabel='$e_2$',ylabel='$e_3$',title='Contacts in the belt (vertical $e_1$)')
left.set_box_aspect((1,1,1));left.view_init(elev=22,azim=32)
left.set_xticks([]);left.set_yticks([]);left.set_zticks([-q,0,q],labels=['−1/√3','0','1/√3'])
t=np.linspace(0,np.pi,1801)
m=np.maximum(np.abs(np.cos(t)),np.abs(np.sin(t)))
exact=np.cos(np.arccos(s*m)-beta)
right.plot(t/np.pi,exact,color='#284c60',lw=2)
right.scatter([0,.5,1],[exact[0],exact[900],exact[-1]],color='#c87944',s=30,zorder=3)
right.axhline(q,color='#87929a',lw=1,ls='--',label='Ambient min. support')
right.set(xlim=(0,1),ylim=(.54,.95),xlabel='Equatorial angle θ/π',ylabel='Support',title='Support restricted to the equator')
right.set_xticks([0,.25,.5,.75,1]);right.grid(alpha=.22);right.legend(loc='lower center',frameon=False,fontsize=7)
fig.savefig(root/'figure-2.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(root/'figure-2.png',dpi=180)
