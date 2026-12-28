"""Illustrate the exact d=3 bipyramid by two projections and the core join."""
from pathlib import Path
import itertools, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
blue='#28648d'; orange='#a85012'; grey='#73808b'; red='#b74143'
fig,(a,b,c)=plt.subplots(1,3,figsize=(8.0,2.95),gridspec_kw={'width_ratios':[1.0,1.05,1.25]})
R=np.sqrt(1/3); A=np.sqrt(2/3); r=.4; z=np.sqrt(1-r*r)-A
P=np.array([[-R,0],[R/2,.5],[R/2,-.5]])
angles=np.linspace(-.14,.14,5); Q=np.column_stack([r*np.cos(angles),r*np.sin(angles)])
assert np.max(P@np.column_stack([np.cos(angles),np.sin(angles)]).T)<r
assert (R+r)**2+z*z<1
# Projection to base plane. All arc points are beyond the face opposite p0.
a.fill(*P.T,facecolor=blue,alpha=.065); a.plot(*np.vstack([P,P[0]]).T,c=blue,lw=1.3)
a.scatter(*P.T,c=blue,s=32,zorder=3);a.scatter(0,0,c=grey,s=16,zorder=3)
t=np.linspace(angles[0],angles[-1],100);a.plot(r*np.cos(t),r*np.sin(t),color=orange,lw=1.05);a.scatter(*Q.T,c=orange,s=14,zorder=4,edgecolors='white',linewidth=.25)
a.plot([r,r],[-.38,.38],color=orange,lw=.9,ls='--');a.annotate('',xy=(r+.16,0),xytext=(r+.015,0),arrowprops={'arrowstyle':'->','color':orange,'lw':1.1});a.text(r+.13,.035,r'$u$',color=orange,ha='center')
a.text(-R-.045,.06,r'$p_0$',color=blue,ha='left');a.text(R/2+.01,.53,r'$p_1$',color=blue);a.text(R/2+.01,-.55,r'$p_2$',color=blue);a.text(r+.045,.14,r'$Q$',color=orange);a.text(-.04,-.05,r'$0$',color=grey,ha='right')
a.set_xlim(-.68,.64);a.set_ylim(-.61,.62);a.set_aspect('equal');a.axis('off');a.set_title('(a) Base projection',color=blue,pad=3)
# Vertical section through the outward normal u and the apices, θ=0.
b.fill([0,R/2,0,-R],[A,0,-A,0],facecolor=blue,alpha=.065)
b.plot([0,R/2,0,-R,0],[A,0,-A,0,A],color=blue,lw=1.1);b.plot([0,0],[-A,A],color=red,lw=1.5)
b.plot([0,r],[-A,z],color=orange,lw=1.35);b.plot([0,r],[z,z],color=grey,lw=.85,ls=':');b.plot([r,r],[0,z],color=grey,lw=.85,ls=':')
b.plot([-.63,.57],[0,0],color=grey,lw=.65,ls='--');b.scatter([0,0],[A,-A],c=blue,s=28,zorder=3);b.scatter([r],[z],c=orange,s=36,zorder=3)
b.text(.034,A+.03,r'$a_+$',color=blue);b.text(.034,-A-.055,r'$a_-$',color=blue);b.text(r+.04,z+.012,r'$x_0$',color=orange);b.text(.21,-.38,r'$1$',color=orange);b.text(.065,.41,r'$2A$',color=red);b.text(r-.03,-.08,r'$r$',color=grey,ha='right');b.text(-.04,z+.035,r'$z$',color=grey,ha='right')
b.set_xlim(-.68,.66);b.set_ylim(-.94,.96);b.set_aspect('equal');b.axis('off');b.set_title('(b) Vertical section',color=blue,pad=3)
# Abstract graph join with two disjoint ellipses and 5+3 vertex representatives.
t=np.linspace(0,2*np.pi,6)[:-1]+np.pi/2; B=np.column_stack([-.70+.46*np.cos(t),.50*np.sin(t)])
C=np.array([[.73,-.45],[.73,0],[.73,.45]])
for i,j in itertools.combinations(range(5),2): c.plot(*B[[i,j]].T,color=blue,lw=.85,alpha=.67,zorder=1)
for v in B:
 for w in C: c.plot(*np.vstack([v,w]).T,color=grey,lw=.62,alpha=.57,zorder=0)
c.add_patch(Ellipse((-.7,0),1.2,1.25,fill=False,edgecolor=blue,lw=.8,ls=':')); c.add_patch(Ellipse((.73,0),.57,1.25,fill=False,edgecolor=orange,lw=.8,ls=':'))
c.scatter(*B.T,c=blue,s=33,zorder=3,edgecolors='white',linewidth=.5);c.scatter(*C.T,c=orange,s=33,zorder=3,edgecolors='white',linewidth=.5)
c.text(-.7,-.81,r'$K_{|P|}$',ha='center',color=blue,fontsize=11);c.text(.73,-.81,r'$\overline{K}_N$',ha='center',color=orange,fontsize=11)
c.text(.02,.85,'all cross pairs',ha='center',color=grey,fontsize=9);c.set_xlim(-1.45,1.22);c.set_ylim(-1.0,1.05);c.set_aspect('equal');c.axis('off');c.set_title('(c) Core join',color=blue,pad=3)
fig.subplots_adjust(left=.01,right=.99,top=.9,bottom=.07,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None});fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
