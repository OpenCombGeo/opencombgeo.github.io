"""Spacing on the identity arc, with exact comparisons for the sample."""
from fractions import Fraction
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
teal='#007977'; gold='#b34719'; navy='#183551'; light='#c7e9e5'
plt.rcParams.update({'text.color':navy,'xtick.color':navy,'ytick.color':navy,'font.size':11})
f,(a,b)=plt.subplots(1,2,figsize=(8.4,3.8),gridspec_kw={'width_ratios':[1,1.25]})
f.subplots_adjust(left=.085,right=.97,bottom=.17,top=.81,wspace=.31)
t=[Fraction(9,10)**(3**i) for i in range(4)]
assert all(0<y<=x**3<x**2 for i,x in enumerate(t) for y in t[i+1:])
t=np.array(list(map(float,t)))
for ax,title in ((a,'Admissible pairs'),(b,'Successive choices')):
 ax.set_title(title,fontsize=14,fontweight='bold',pad=13,color=navy)
 ax.spines[['top','right']].set_visible(False)
 ax.spines[['bottom','left']].set_color('#a6b8bf')
 ax.tick_params(length=3)
 ax.set(xlim=(0,1),xticks=[0,.25,.5,.75,1],xticklabels=['0','0.25','0.5','0.75','1'])
x=np.linspace(0,1,400)
a.fill_between(x,0,x**3,color=light)
a.plot(x,x**3,color=teal,lw=2)
a.plot(x,x**2,color=gold,lw=1.6,ls='--')
a.text(.83,.35,'$y=x^3$',ha='center',color=teal)
a.text(.4,.55,'$y=x^2$',ha='center',color=gold)
a.set(ylim=(0,1),yticks=[0,.5,1],yticklabels=['0','0.5','1'])
a.set_xlabel('Earlier term  $x$',color=navy)
a.set_ylabel('Later term  $y$',color=navy)
b.set(ylim=(3.5,-.5),yticks=range(4),yticklabels=['$t_%d$'%i for i in range(1,5)])
b.set_xlabel('Parameter',color=navy)
for i,u in enumerate(t):
 if i:
  b.plot([0,u],[i,i],color=light,lw=11,solid_capstyle='butt')
  b.plot([0,u],[i,i],color=teal,lw=1.2)
  b.scatter([0],[i],s=40,c='white',edgecolors=teal,zorder=4,clip_on=False)
  b.plot([t[i-1],u],[i-1,i],color=navy,ls=':',lw=1.4)
  a.scatter(t[i-1],u,color=navy,s=52,zorder=5,edgecolors='white',linewidths=.8)
 b.scatter(u,i,color=navy,s=52,zorder=5,edgecolors='white',linewidths=.8)
 b.text(u+.043 if i else u-.05,i+.16 if i else i-.08,('$t_{%d}^3$'%i if i else '0.9'),ha='left' if i else 'right',va='center')
f.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
f.savefig('figure-1.png',dpi=220)
