from pathlib import Path
import numpy as np
from math import cosh, sinh, acos, acosh, log
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib import rcParams

root=Path(__file__).resolve().parent
rcParams.update({'font.family':'DejaVu Sans','font.size':10.2,
                 'mathtext.fontset':'stix','pdf.fonttype':42})
ink='#263d41'; teal='#367469'; light='#d8e9e3'; orange='#a65520'

# Upper-half-plane example from the exact argument.
h=log(2)
a=np.sqrt((cosh(h)-1)/2)
v=np.array([-a,1.]);w=np.array([a,1.])
u=np.array([-a,2.]);xp=np.array([a,2.])
def dist(p,q):
    return acosh(1+np.sum((p-q)**2)/(2*p[1]*q[1]))
assert abs(dist(v,w)-h)<1e-12
assert abs(dist(v,u)-h)<1e-12
assert abs(dist(w,xp)-h)<1e-12
assert dist(u,xp)<h and dist(w,u)>h

# The finite-radius hyperbolic circle about w and its allowed arc.
cw=np.array([w[0],w[1]*cosh(h)]);rw=w[1]*sinh(h)
cu=np.array([u[0],u[1]*cosh(h)]);ru=u[1]*sinh(h)
t0=np.arctan2(xp[1]-cw[1],xp[0]-cw[0])
t1=np.arctan2(v[1]-cw[1],v[0]-cw[0])
while t1<t0:t1+=2*np.pi
assert t1-t0<np.pi
tt=np.linspace(t0,t1,80)
arc=cw+rw*np.c_[np.cos(tt),np.sin(tt)]
x=arc[39]
assert abs(dist(w,x)-h)<1e-12 and dist(u,x)<h

fig, (ax,ay)=plt.subplots(1,2,figsize=(7.1,3.35),
                           gridspec_kw={'width_ratios':[1.0,1.28]})
fig.text(.032,.952,'Non-expansive ideal rays',ha='left',va='top',fontweight='semibold',color=ink,fontsize=11)
ax.set_aspect('equal');ax.set_xlim(-1.27,1.2);ax.set_ylim(.28,3.0);ax.axis('off')
ax.add_patch(Circle(cu,ru,facecolor=light,edgecolor=teal,lw=1,alpha=.48))
ax.add_patch(Circle(cw,rw,facecolor='none',edgecolor=teal,lw=1))
ax.plot(arc[:,0],arc[:,1],color=orange,lw=2.3,zorder=3)
# Geodesic segments joining v,w and u,x' are circular arcs centered on y=0.
def geo(p,q,**kw):
    if abs(p[0]-q[0])<1e-10:
        ax.plot([p[0],q[0]],[p[1],q[1]],**kw);return
    c=(np.dot(p,p)-np.dot(q,q))/(2*(p[0]-q[0]))
    r=np.hypot(p[0]-c,p[1])
    ang=np.linspace(np.arctan2(p[1],p[0]-c),
                    np.arctan2(q[1],q[0]-c),100)
    ax.plot(c+r*np.cos(ang),r*np.sin(ang),**kw)
geo(v,w,color=ink,lw=1.1,zorder=4)
geo(u,xp,color=teal,lw=1.1,ls='--',zorder=4)
for p,q in [(v,u),(w,xp)]:
    geo(p,q,color=ink,lw=1.0,zorder=4)
    ax.annotate('',xy=(q[0],2.90),xytext=(q[0],q[1]+.06),
                arrowprops=dict(arrowstyle='->',lw=.8,color=ink,ls=':'),zorder=4)
geo(w,x,color=orange,lw=.9,ls='--',zorder=4)
for p,label,off,col in [(v,'$v$',(-.19,-.12),ink),
                        (w,'$w$',(.06,-.12),ink),
                        (u,'$u$',(-.24,.0),teal),
                        (xp,"$x'$",(.10,.0),teal),
                        (x,'$x$',(-.19,.08),orange)]:
    ax.scatter(*p,s=24,color=col,zorder=5)
    ax.text(p[0]+off[0],p[1]+off[1],label,color=col,fontsize=11,zorder=6)
ax.text(0,2.90,r'$\xi=\infty$',color=ink,ha='center',va='bottom',fontsize=10)
ax.text(0,.35,'Forbidden arc',ha='center',color=orange,fontsize=10)

fig.text(.495,.952,'Sharp examples',ha='left',va='top',fontweight='semibold',color=ink,fontsize=11)
ay.set_aspect('equal');ay.set_xlim(-2.2,2.2);ay.set_ylim(-1.5,1.45);ay.axis('off')
# Angle-preserving radial diagram: vertices and contact edges, not a Euclidean packing.
for n,c,r,spokes,formula in [(5,-1.10,.83,False,r'$C_5,\ \chi=3$'),
                            (7,1.03,.90,True,r'$C_7$ + center, $\chi=4$')]:
    theta=np.linspace(0,2*np.pi,n,endpoint=False)+np.pi/2
    pts=np.c_[c+r*np.cos(theta),r*np.sin(theta)]
    for i in range(n):
        p,q=pts[i],pts[(i+1)%n]
        ay.plot([p[0],q[0]],[p[1],q[1]],color=ink,lw=1.1)
    if spokes:
        for p in pts:ay.plot([c,p[0]],[0,p[1]],color=teal,lw=.85)
        ay.scatter([c],[0],s=35,color=teal,zorder=4)
    ay.scatter(pts[:,0],pts[:,1],s=32,color=ink,zorder=4)
    ay.text(c,-1.19,formula,ha='center',color=ink,fontsize=11)
ay.text(0,-1.43,'Contact graphs (schematic)',ha='center',fontsize=9.4,color=ink)
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.89,wspace=.21)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
