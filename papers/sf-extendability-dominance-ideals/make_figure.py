"""Reproduce the two-panel illustrative geometry. No proof depends on the figure."""
import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10.2,
                     'mathtext.fontset':'dejavuserif','pdf.fonttype':42,
                     'axes.linewidth':.8,'savefig.dpi':180})
blue='#227389';red='#b54d48';gray='#777777';dark='#26353b';light='#c5d5d8'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[1,1.22]})
fig.subplots_adjust(left=.04,right=.98,bottom=.06,top=.89,wspace=.22)
ax=axs[0]
a=np.array([0.,0.]); b=np.array([1.,0.]); p=np.array([.18,.75]);q=np.array([1.13,.91])
for uv,col in [(np.stack([a,q]),blue),(np.stack([b,p]),red)]:
    ax.plot(*uv.T,color=col,lw=2.1,zorder=3)
ax.plot([-.13,1.25],[0,0],color=gray,lw=1,ls='--',zorder=1)
ax.scatter([a[0],b[0],p[0],q[0]],[a[1],b[1],p[1],q[1]],s=23,c=[blue,red,red,blue],edgecolor='white',linewidth=.45,zorder=4)
height=1/(q[0]/q[1]-(p[0]-1)/p[1])
ax.scatter([q[0]/q[1]*height],[height],marker='o',facecolors='white',edgecolors=dark,s=26,zorder=6)
for pos,s,off in [(a,'$a$',(-.025,-.105)),(b,'$b$',(-.02,-.105)),(p,'$p$',(-.07,.08)),(q,'$q$',(.035,.045))]:
    ax.text(pos[0]+off[0],pos[1]+off[1],s,ha='center',va='center',color=dark,fontsize=12)
ax.text(.58,.13,r'$p\prec_i q$',ha='center',va='center',fontsize=11,color=dark)
ax.set(xlim=(-.2,1.35),ylim=(-.14,1.10),aspect='equal');ax.axis('off');ax.set_title('(a) Comparable pair',fontsize=10.4,pad=3,color=dark)
ax=axs[1]
A=(-1.,0.);B=(1.,0.);U=[(-.73,.69),(0.,1.),(.73,.69)];L=[(-.5,-.87),(.5,-.87)];m=(.22,.30)
poly=np.array([A]+U+[B]+L[::-1])
ax.add_patch(Polygon(poly,closed=True,facecolor='#f4f7f7',edgecolor=gray,lw=1.1,zorder=1))
ax.add_patch(Polygon([A,B,U[1]],closed=True,facecolor='#dfeeea',edgecolor='#86a69b',lw=1,linestyle='--',zorder=2))
ax.plot([A[0],B[0]],[A[1],B[1]],color=dark,lw=1.55,ls='--',zorder=3)
upper=np.array([A]+U+[B]);lower=np.array([A]+L+[B])
ax.plot(*upper.T,color=blue,lw=1.8,zorder=4);ax.plot(*lower.T,color=red,lw=1.8,zorder=4)
ax.plot([U[1][0],m[0]],[U[1][1],m[1]],color=blue,lw=1.5,zorder=5)
ax.scatter(*np.array([A,B]+U+L).T,c=[dark,dark]+[blue]*3+[red]*2,s=19,edgecolor='white',linewidth=.45,zorder=6)
ax.scatter(*m,c=blue,s=22,edgecolor='white',linewidth=.4,zorder=6)
for pt,tag,off in [(A,'$A$',(-.13,-.01)),(B,'$B$',(.13,-.01)),(U[0],'$u_1$',(-.08,.12)),(U[1],'$u_2$',(0,.12)),(U[2],'$u_3$',(.08,.12)),(L[0],'$l_1$',(-.08,-.13)),(L[1],'$l_2$',(.08,-.13)),(m,'$b_{u_2}$',(.25,-.03))]:
    ax.text(pt[0]+off[0],pt[1]+off[1],tag,ha='center',va='center',fontsize=10.8,color=dark)
ax.set(xlim=(-1.28,1.28),ylim=(-1.04,1.18),aspect='equal');ax.axis('off');ax.set_title('(b) Boundary arcs',fontsize=10.4,pad=3,color=dark)
fig.savefig('figure-1.pdf',metadata={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'Creator':'OpenCombGeo'})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
