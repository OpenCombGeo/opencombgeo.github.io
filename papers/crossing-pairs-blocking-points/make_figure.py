"""Ordered sectors in a four-block example; the spacing is schematic."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
navy='#253b54';teal='#08786e'; rust='#a74324'
fig,(left,right)=plt.subplots(1,2,figsize=(8,3.55))
for ax in [left,right]:
    ax.set_aspect('equal')
    ax.axis('off')
def cross(ax,x,y,t,lw):
    ax.plot([x-t,x+t],[y,y],color=navy,lw=lw)
    ax.plot([x,x],[y-t,y+t],color=navy,lw=lw)
left.set(xlim=(-1,17),ylim=(-1,17))
for i in range(4):
    for j in range(4):
        x=4*i+j;y=4*i+3-j
        cross(left,x,y,.36,1.6)
        if i<3 and j==1 or i==3 and j<3:
            d=1 if i<3 else -1
            left.arrow(x,y,.62,.62*d,width=.075,head_width=.36,head_length=.29,length_includes_head=True,color=teal if i<3 else rust)
        if (i,j)==(3,3):
            left.scatter([x-.20,x+.20],[y+.20,y-.20],s=13,color=rust)
right.set(xlim=(-1.5,2.1),ylim=(-1.5,2.1))
right.fill([0,1.92,1.92,0],[0,0,1.92,1.92],color='#e0f3ef')
cross(right,0,0,1.13,2.0)
right.plot([-.68,1.68],[-.29,1.45],lw=1.5,color=teal)
right.scatter([-.68,1.68],[-.29,1.45],s=40,color=teal,zorder=3)
right.text(-.23,-.27,'$c$',fontsize=15,color=navy)
right.text(-.88,-.47,'$p$',fontsize=15,color=teal)
right.text(1.48,1.56,'$q$',fontsize=15,color=teal)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.02)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
