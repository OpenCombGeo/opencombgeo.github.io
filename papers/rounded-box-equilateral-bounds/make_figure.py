from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.65),gridspec_kw={'width_ratios':[1,1.30]})
# Euclidean parallel body of rectangle [-1,1] x [-.65,.65]
eps=.44
a.add_patch(FancyBboxPatch((-1-eps,-.65-eps),2+2*eps,1.3+2*eps,boxstyle=f"round,pad=0,rounding_size={eps}",facecolor='#e5f1ed',edgecolor='#307963',linewidth=1.6))
a.add_patch(Rectangle((-1,-.65),2,1.3,facecolor='#fafafa',edgecolor='#314f63',linewidth=1.3,linestyle='--'))
q=np.array([1.,.65]); z=q+eps*np.array([.6,.8])
a.plot([q[0],z[0]],[q[1],z[1]],color='#b44d38',lw=1.7)
a.scatter(*q,s=22,color='#314f63',zorder=4)
a.scatter(*z,s=22,color='#b44d38',zorder=4)
a.annotate(r'$z$',z,xytext=(7,-2),textcoords='offset points')
a.annotate(r'$\varepsilon$', (q+z)/2, xytext=(3,-10),textcoords='offset points',color='#b44d38')
a.text(0,-.08,'box',ha='center',color='#314f63')
a.set(xlim=(-1.61,1.70),ylim=(-1.24,1.30),aspect='equal');a.axis('off')
a.set_title('Distance to the box',fontsize=11)
s=.63;t=.32
u=np.linspace(0,1,1000);r=5
for j in range(1,r):b.axvline(j/r,color='#a5a9ab',lw=.8,ls=':')
b.axvspan(.6,.8,color='#e8a88f',alpha=.18);b.axvspan(.2,.4,color='#92bed6',alpha=.18)
b.plot(u,np.maximum(s-u,0),color='#b44d38',lw=1.8,label=r'$U_s(u)$')
b.step([0,t,1],[0,1,1],where='post',color='#266e97',lw=1.7,label=r'$V_t(u)$')
b.scatter([s,t],[0,0],s=12,color=['#b44d38','#266e97'],zorder=4)
b.set_xticks([0,t,s,1],['0',r'$t$',r'$s$','1']);b.set_yticks([0,1])
b.set(xlim=(0,1),ylim=(-.06,1.14),xlabel=r'$u$')
b.legend(loc='center right',fontsize=9,frameon=False)
b.set_title('One exceptional cell per factor',fontsize=11)
fig.tight_layout(pad=.9)
for suff in ('pdf','png'):fig.savefig(p/f'figure-1.{suff}',dpi=220,bbox_inches='tight',facecolor='white')
