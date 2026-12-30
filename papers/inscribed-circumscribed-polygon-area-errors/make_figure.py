"""Illustrate the exact finite anchored construction, not a numerical experiment."""
from pathlib import Path
from fractions import Fraction as Q
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
import numpy as np
from check_green_exact import det, outer, c
root=Path(__file__).resolve().parent
V=[(Q(0),Q(-1)),(Q(1),Q(-1)),(Q(2),Q(0)),(Q(1),Q(1)),(Q(1),Q(2))]
reps=[0,2,3]
assert c(V[1:3])+c(V[3:])==3
assert outer(V,reps)<=3
def path(gens):
    start=-np.sum(np.array(gens,float),axis=0)
    seq=np.array(gens+ [tuple(-x for x in z) for z in gens],float)
    return np.vstack([start,start+np.cumsum(2*seq,axis=0)])
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(s,v):return tuple(s*a for a in v)
W=[V[0],add(V[1],V[2]),add(V[3],V[4])]
U=[(Q(0),Q(0)) for _ in reps]
X=V+[tuple(-z for z in V[0])]
for j,(a,b) in enumerate(zip(reps,reps[1:]+[len(V)])):
    p,q=X[a],X[b];den=det(p,q)
    assert den>0
    U[j]=add(U[j],p)
    for v in X[a+1:b]:
        U[j]=add(U[j],mul(det(v,q)/den,p))
        component=mul(det(p,v)/den,q)
        if j==len(reps)-1:component=mul(-1,component)
        U[(j+1)%len(reps)]=add(U[(j+1)%len(reps)],component)
assert c(U)-c(V)==outer(V,reps)
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif','pdf.fonttype':42,'ps.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,3.15),gridspec_kw={'width_ratios':[1,1.12]})
ax.set_aspect('equal')
for G,fc,ec,ls,lw in [(U,'#edf5f2','#467b72','-',1.6),(V,'#fffdf9','#303b43','-',1.6),(W,'#f5e8d5','#9a612d','--',1.6)]:
    ax.add_patch(Polygon(path(G),closed=True,facecolor=fc,edgecolor=ec,linestyle=ls,lw=lw))
# Highlight the full shared vertical side of all three polygons.
A=path(V)
ax.plot(A[:2,0],A[:2,1],color='#4a568f',lw=3)
ax.annotate('shared side',xy=(A[0,0],(A[0,1]+A[1,1])/2),xytext=(-4.4,-5.7),
            color='#4a568f',fontsize=8,ha='center',arrowprops={'arrowstyle':'->','color':'#4a568f','lw':.8})
ax.autoscale_view();ax.margins(.12);ax.set_axis_off()
ax.legend([Line2D([0],[0],color=c,lw=1.6,ls=l) for c,l in [('#467b72','-'),('#303b43','-'),('#9a612d','--')]],['outer $H$','body $K$','inner $h$'],loc='upper center',bbox_to_anchor=(.5,1.06),frameon=False,ncol=3,fontsize=8,handlelength=1.3,columnspacing=.8)
ax.set_title('(a) Containing and contained hexagons',fontsize=9.6,pad=14)
xs=[-1.6,-1,0,1,2,2.6]
F=[0,1,3,4,5,5];B=[0,0,3,5,5,5]
bx.step(xs,F,where='post',color='#303b43',lw=2,label='$F$')
bx.step(xs,B,where='post',color='#9a612d',lw=1.7,ls='--',label='$B$')
bx.fill_between(xs,F,B,step='post',color='#c4a676',alpha=.38)
for x in [0,1]:bx.axvline(x,color='#76958e',ls=':',lw=1)
bx.set_xticks([-1,0,1,2]);bx.set_yticks(range(6));bx.set_xlim(xs[0],xs[-1]);bx.set_ylim(-.12,5.5)
bx.set_xlabel('projective slope',fontsize=9)
bx.set_ylabel('projected weight',fontsize=9)
bx.set_title('(b) Reference error',fontsize=9.6,pad=8)
bx.legend(loc='lower right',frameon=False,ncol=2,fontsize=9)
bx.spines[['top','right']].set_visible(False)
fig.subplots_adjust(left=.025,right=.98,bottom=.15,top=.84,wspace=.31)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Creator':'OpenCombGeo figure','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
