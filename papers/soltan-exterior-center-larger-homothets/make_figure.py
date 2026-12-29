#!/usr/bin/env python3
"""Draw two planar examples of the support dichotomy. Schematic, not a proof."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.titlesize':11,'font.family':'DejaVu Sans','pdf.fonttype':42,'ps.fonttype':42,'mathtext.fontset':'dejavusans'})
fig,axs=plt.subplots(1,2,figsize=(7.4,3.3),dpi=180)
blue='#246b80'; fill='#dcebf0'; amber='#a76c22'; dark='#293942'; gray='#85939b'
a,b=axs
# Epigraph of x^2, tangents through (-1,1),(1,1) meeting at (0,-1).
x=np.linspace(-1.85,1.85,501);top=3.0
a.fill_between(x,x*x,top,where=x*x<=top,color=fill,zorder=0)
a.plot(x,x*x,color=blue,lw=2.1,zorder=1)
a.plot(x,-2*x-1,color=gray,lw=1.25,ls='--'); a.plot(x,2*x-1,color=gray,lw=1.25,ls='--')
for i,t in enumerate([-1.,1.]):
 u=np.array([2*t,-1.]);u/=np.linalg.norm(u);v=np.array([t,t*t]);q=v+.42*u
 a.scatter(*v,color=blue,s=28,zorder=4)
 a.scatter(*q,color=amber,s=32,zorder=4)
 a.add_patch(FancyArrowPatch(v,q,arrowstyle='-|>',mutation_scale=12,color=amber,lw=1.4,zorder=3))
 if i==0: a.text(v[0]+.10,v[1]+.10,r'$a_1$',color=blue);a.text(q[0]-.08,q[1]-.28,r'$x_1$',color=amber,ha='center')
 else: a.text(v[0]-.37,v[1]+.10,r'$a_2$',color=blue);a.text(q[0]+.05,q[1]-.28,r'$x_2$',color=amber,ha='center')
a.scatter(0,-1,s=35,facecolors='none',edgecolors=dark,lw=1.45,zorder=5);a.text(.50,-1.13,'exterior\nintersection',color=dark,ha='left',va='top',fontsize=8)
a.text(0,2.38,r'$C$',color=blue,ha='center',fontsize=14)
a.set(xlim=(-2.0,2.0),ylim=(-1.72,3.0));a.set_aspect('equal');a.axis('off');a.set_title('(a) Exterior intersection',fontweight='bold',loc='left')
# A bounded segment plus vertical recession ray: strip 0 <= x <= 1, y >= 0.
b.fill_between([-.78,.78],[0,0],[3.0,3.0],color=fill,zorder=0)
for xx in [-.78,.78]: b.plot([xx,xx],[-.65,3.0],ls='--',lw=1.2,color=gray);b.plot([xx,xx],[0,3.0],lw=2,color=blue)
b.plot([-1.28,1.28],[0,0],ls='--',color=gray,lw=1.2);b.plot([-.78,.78],[0,0],color=amber,lw=3.1,zorder=3)
b.scatter([-.78,.78],[0,0],s=33,color=amber,zorder=4)
b.text(0,-.28,r'$A=\operatorname{conv}(V)$',ha='center',color=amber,fontsize=9)
for xx in [-.39,0,.39]:b.add_patch(FancyArrowPatch((xx,.4),(xx,2.52),arrowstyle='-|>',mutation_scale=13,lw=1.2,color=blue))
b.text(0,2.74,r'$R=\operatorname{rec} C$',ha='center',color=blue,fontsize=9)
b.text(1.0,1.38,r'$C=A+R$',color=blue,fontsize=10)
b.set(xlim=(-1.65,2.05),ylim=(-1.00,3.0));b.set_aspect('equal');b.axis('off');b.set_title('(b) Compact core and recession',fontweight='bold',loc='left')
fig.subplots_adjust(left=.035,right=.98,bottom=.07,top=.88,wspace=.18)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
