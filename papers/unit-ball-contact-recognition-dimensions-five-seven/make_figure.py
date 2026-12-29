"""Illustrative coordinate projection; no geometry computation is needed."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig, (a,b) = plt.subplots(1,2,figsize=(8.6,2.7),gridspec_kw={'width_ratios':[1.8,1]})
base='#1f5369'; tooth='#c95831'; lower='#40867c'
# Each box represents the projected coordinate bounds, not all lattice points.
for i in range(3):
 x=24*i
 a.add_patch(Rectangle((x-3,-1),6,12,fc=tooth,alpha=.16,ec='none'))
 a.add_patch(Rectangle((x-3,-1),6,12,fc='none',ec=tooth,lw=1.5))
 a.plot([x,x],[-2,11],color=tooth,lw=.6,ls=':')
 a.text(x,11.8,('$T+\\alpha$' if i==1 else rf'$T+{i}\alpha$') if i else '$T$',ha='center',fontsize=9)
a.plot([-12,60],[0,0],color=base,lw=3)
a.plot([-12,-12],[-.7,.7],color=base,lw=2)
a.plot([60,60],[-.7,.7],color=base,lw=2)
a.text(12,-1.6,r'$V$ (in $h$)',ha='center',color=base,fontsize=10)
a.annotate('',(24,-4),(0,-4),arrowprops=dict(arrowstyle='<->',color='#555555',lw=1))
a.text(12,-5.3,r'$24$',ha='center',fontsize=9)
a.set(xlim=(-14,62),ylim=(-6,14),xlabel=r'$x_1$',ylabel=r'$x_d$')
a.set_xticks([0,24,48]);a.set_yticks([0,8]);a.spines[['right','top']].set_visible(False)
b.add_patch(Rectangle((-3,-1),6,12,fc=tooth,alpha=.15,ec='none'))
b.add_patch(Rectangle((-3,-1),6,12,fc='none',ec=tooth,lw=1.5))
b.add_patch(Rectangle((-3,-9),6,12,fc=lower,alpha=.16,ec='none'))
b.add_patch(Rectangle((-3,-9),6,12,fc='none',ec=lower,lw=1.5,ls='--'))
b.plot([-4,4],[0,0],color=base,lw=1.2)
b.text(0,7,r'$T$',fontsize=10,ha='center',color=tooth)
b.text(0,-6,r'$T-\beta$',fontsize=10,ha='center',color=lower)
b.text(0,1.15,r'$T_0$',fontsize=9,ha='center')
b.set(xlim=(-4.4,4.4),ylim=(-10,12),xlabel=r'$x_1$',ylabel=r'$x_d$')
b.set_xticks([-3,0,3]);b.set_yticks([-9,-1,3,11]);b.spines[['right','top']].set_visible(False)
fig.tight_layout(pad=.5,w_pad=2)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
