"""Generate the schematic, not a numerical experiment."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.7,3.8),gridspec_kw={'width_ratios':[1.25,1]})
teal='#17736b'; gold='#b77639'; ink='#203d43'; pale='#dae9e6'
ax=axs[0]
t=np.linspace(.05,1,200)
curve=np.column_stack([1.5*t,1.1*(t**1.65)])
ax.plot(curve[:,0],curve[:,1],color='#a4b9b6',lw=1.6)
early=np.array([.15,.42,.68])
late=.88; target=.965
ax.scatter(1.5*early,1.1*early**1.65,s=30,c=teal,zorder=4)
ax.text(.22,.37,'Earlier anchors',color=teal,fontsize=9)
for q in early:
    ax.axvline(1.5*q,color='#d1d8d6',ls=':',lw=.7)
    ax.axhline(1.1*q**1.65,color='#d1d8d6',ls=':',lw=.7)
xl=np.array([1.5*late,1.1*late**1.65]); xi=np.array([1.5*target,1.1*target**1.65]); a=np.array([1.5,1.1])
ax.add_patch(Circle(a,.28,fc=pale,ec=teal,ls='--',lw=1,alpha=.72))
ax.scatter(*xl,c=gold,s=35,zorder=5); ax.annotate(r'$x_L$',xl,xytext=(-31,-16),textcoords='offset points',color=gold)
ax.scatter(*xi,c=ink,s=33,zorder=5); ax.annotate(r'$x_i$',xi,xytext=(8,-12),textcoords='offset points',color=ink)
ax.scatter(*a,c=teal,s=40,marker='x',zorder=8);ax.annotate(r'Limit $a$',a,xytext=(-6,19),textcoords='offset points',ha='center',color=teal)
ax.set_xlim(0,1.9);ax.set_ylim(-.1,1.5);ax.set_aspect('equal');ax.set_title('Finite distance measurements',color=ink,pad=12);ax.set_xlabel('Varying coordinate');ax.set_ylabel('Varying coordinate')
ax.set_xticks([]);ax.set_yticks([])
ax=axs[1]
u=np.linspace(-.75,.65,140); y=.65*u+.25*u*u
ax.plot(u,y,c=teal,lw=2)
ax.axhline(0,color='#c4cecc',lw=.8);ax.axvline(0,color='#c4cecc',lw=.8)
ax.scatter(0,0,c=ink,s=44,zorder=5);ax.text(-.09,-.18,r'$x_i$',color=ink)
ax.annotate('',xy=(.62,.403),xytext=(0,0),arrowprops={'arrowstyle':'->','color':gold,'lw':2})
ax.plot([0,.62],[0,0],c=gold,ls=':',lw=1);ax.plot([.62,.62],[0,.403],c=gold,ls=':',lw=1)
ax.text(.29,-.13,r'$v_1>0$',color=gold);ax.text(.66,.16,r'$v_2>0$',color=gold)
ax.text(-.65,.53,'Local analytic stratum',color=teal,fontsize=9)
ax.set_xlim(-.9,1.05);ax.set_ylim(-.5,.85);ax.set_aspect('equal');ax.set_title('A favorable tangent',color=ink,pad=12);ax.set_xticks([]);ax.set_yticks([])
for ax in axs:
    for side in ['top','right']:ax.spines[side].set_visible(False)
    for side in ['bottom','left']:ax.spines[side].set_color('#c4cecc')
fig.tight_layout(pad=1.3,w_pad=2.2)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
