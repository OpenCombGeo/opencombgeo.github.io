"""Generate the alternating unit-strut and circle-chord diagrams."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
root=Path(__file__).resolve().parent
intervals=[(-.78,-.46),(-.23,.12),(.39,.75)]
red='#a94732';blue='#236595';gray='#585859'
w=lambda u:np.array([np.sin(u),-np.cos(u)])
pts=[np.zeros(2)];aps=[]
for a,b in intervals:
    aps.append(pts[-1]-w(a))
    pts.append(pts[-1]+w(b)-w(a))
pts=np.array(pts);aps=np.array(aps)
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.50),gridspec_kw={'width_ratios':[1.06,1.10]})
def line(ax,a,b,c,ls='-',lw=1.5,z=2):
    ax.plot([a[0],b[0]],[a[1],b[1]],ls,color=c,lw=lw,zorder=z,solid_capstyle='round')
for i,c in enumerate(aps):
    line(ax,pts[i],c,'#8e8d8a','--',.85)
    line(ax,pts[i+1],c,'#8e8d8a','--',.85)
    line(ax,pts[i],pts[i+1],red,lw=2.6)
for i in range(len(aps)-1): line(ax,aps[i],aps[i+1],blue,lw=2.6)
line(ax,pts[-1],aps[0],gray,lw=1.65);line(ax,aps[-1],pts[0],gray,lw=1.65)
ax.scatter(*pts.T,s=14,color=red,zorder=3);ax.scatter(*aps.T,s=14,color=blue,zorder=3)
def tag(ax,p,t,xy):
    ax.annotate(t,p,xytext=xy,textcoords='offset points',ha='center',va='center',fontsize=9)
for i,p in enumerate(pts):
    tag(ax,p,['$A$','$p_1$','$p_2$','$D$'][i],[(-8,0),(0,-10),(0,-10),(8,0)][i])
for i,p in enumerate(aps):tag(ax,p,'$y_'+str(i+1)+'$',[(6,8),(0,9),(-5,8)][i])
ax.set_xlim(-.15,1.19);ax.set_ylim(-.35,1.00)
t=np.linspace(-.98,.96,192);curve=np.array([w(u) for u in t])
bx.plot(*curve.T,color='#9d9b96',lw=1.0,ls=':')
for i,(a,b) in enumerate(intervals):
    line(bx,w(a),w(b),red,lw=2.7)
    if i+1<len(intervals):line(bx,w(b),w(intervals[i+1][0]),blue,lw=2.7)
for a,b in intervals:bx.scatter([w(a)[0],w(b)[0]],[w(a)[1],w(b)[1]],color='#3f3c38',s=12,zorder=3)
for i,(a,b) in enumerate(intervals):tag(bx,(w(a)+w(b))/2,'$I_'+str(i+1)+'$',(0,-11))
for i in range(2):tag(bx,(w(intervals[i][1])+w(intervals[i+1][0]))/2,'$J_'+str(i+1)+'$',(0,11))
for u in [intervals[0][0],intervals[-1][1]]:line(bx,.40*w(u),w(u),'#b2ada7','--',.8,z=0)
bx.set_xlim(-.88,.86);bx.set_ylim(-1.25,-.30)
for ax in (ax,bx):ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.96,wspace=.10)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
