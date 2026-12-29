"""Opposite midpoints and local averaging regions on the triangular grid."""
import numpy as np
from matplotlib import pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8,2.95),gridspec_kw={'width_ratios':[1,1.14]})
ink,teal,red,gray='#173752','#00746c','#ab4129','#9bafbf'
for p in (ax,bx):
    p.axis('off')
    p.set_aspect('equal')
l=2.76
H=l*np.sqrt(3)/2
h=(4-l*l/4)**.5
q=np.arange(7)*np.pi/3
X,Y=l*np.cos(q),l*np.sin(q)
ax.plot(X,Y,lw=1.35,c=ink)
for x,y in zip(X[:-1],Y[:-1]):
    ax.plot([0,x],[0,y],lw=.9,c=gray,zorder=0)
ax.scatter(X,Y,s=26,color=ink,zorder=4)
ax.scatter(0,0,s=31,color=ink,zorder=4)
ax.text(-.4,-.14,'$p$',fontsize=12,color=ink,ha='center')
for t,s in [(1,'+'),(-1,'-')]:
    ax.plot([0,0],[t*(H-h),t*H],color=teal,ls='--',lw=1.45)
    ax.scatter(0,t*H,c=teal,s=26,zorder=5)
    ax.text(0,t*(H+.38),'$M^'+s+'$',ha='center',va='center',fontsize=11,color=teal)
    for u in [-1,1]:
        ax.plot([u*l/2,0],[t*H,t*(H-h)],color=red,lw=1.12)
    ax.scatter(0,t*(H-h),c=red,s=32,zorder=6)
    ax.text(.19,t*(H-h-.13),'$z^'+s+'$',va='center',fontsize=11,color=red)
ax.set(xlim=(-3.17,3.17),ylim=(-3.2,3.2))
k=3
def pt(i,j):return (i+j*.5, np.sqrt(3)*j*.5)
def B(c):return {(i+c,j) for i in range(-k,k+1) for j in range(-k,k+1) if abs(i+j)<=k}
a,b=B(0),B(1)
for i,j in sorted(a|b):
    for r,s in ((1,0),(0,1),(-1,1)):
        if (i+r,j+s) in a|b:
            bx.plot(*zip(pt(i,j),pt(i+r,j+s)),color='#cfdae1',lw=.72,zorder=0)
    bx.scatter(*pt(i,j),c=teal if (i,j) not in b else red if (i,j) not in a else ink,s=16,zorder=3)
for c,col,ls in ((0,teal,'-'),(1,red,'--')):
    bx.plot(k*np.cos(q)+c,k*np.sin(q),c=col,lw=1.55,ls=ls,zorder=2)
    bx.scatter(c,0,edgecolors='white',linewidth=1,s=55,c=col,zorder=4)
bx.text(-2.2,2.69,'$B_k$',fontsize=12,color=teal,ha='center')
bx.text(3.43,-2.88,'$B_k+a$',fontsize=12,color=red,ha='center')
bx.set(xlim=(-3.37,4.37),ylim=(-3.25,3.25))
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.99,wspace=.10)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=215)
