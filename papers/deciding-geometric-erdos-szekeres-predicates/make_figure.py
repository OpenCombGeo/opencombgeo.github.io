"""Finite witness in Bukh and Matoušek's example, preprint p. 6."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
navy='#183551'; teal='#047d80'; gold='#b34719'; light='#d6eeeb'
plt.rcParams.update({'text.color':navy,'xtick.color':navy,'ytick.color':navy,'font.size':11})
f,(a,b)=plt.subplots(1,2,figsize=(8.4,3.8),gridspec_kw={'width_ratios':[1,1.35]})
f.subplots_adjust(left=.07,right=.97,bottom=.15,top=.81,wspace=.31)
x=np.linspace(4,12,100)
a.fill_between(x,x+1,2*x,color=light)
a.plot(x,x+1,color=teal);a.plot(x,2*x,color=teal)
a.text(10.3,9,'$y=x+1$',ha='center',color=teal)
a.text(8.7,21,'$y=2x$',ha='center',color=teal)
a.set(xlim=(3.8,12.4),ylim=(4,24.5),xticks=[4,6,8,10,12],yticks=[4,8,12,16,20,24])
for ax,t in zip((a,b),('All ordered pairs','Admissible next terms')):
 ax.set_title(t,fontsize=14,fontweight='bold',pad=14,color=navy)
 ax.spines[['top','right']].set_visible(False)
 ax.spines[['bottom','left']].set_color('#a6b8bf')
 ax.tick_params(length=3)
 ax.text(.5,-.17,'Earlier term  $x$' if ax==a else 'Later term  $y$',ha='center',transform=ax.transAxes)
 ax.text(-.15 if ax==a else -.10,.5,'Later term  $y$' if ax==a else 'Earlier term  $x$',va='center',rotation=90,transform=ax.transAxes)
b.set(xlim=(5.8,24.6),ylim=(12.7,5.3),xticks=[7,10,12,16,20,24],yticks=range(6,13))
b.axvline(12,color=gold,lw=1.6,ls='--')
for i in range(6,13):
 b.plot([i+1,2*i],[i,i],color=light,lw=11,solid_capstyle='butt')
 b.plot([i+1,2*i],[i,i],color=teal,lw=1.2,marker='|',ms=11)
 for j in range(i+1,13):
  assert i+1<=j<=2*i
  for ax,u,v in [(a,i,j),(b,j,i)]:
   ax.scatter(u,v,c=gold if j==12 else navy,s=36,zorder=4,edgecolors='white',linewidths=.6)
assert max(i+1 for i in range(6,13))>min(2*i for i in range(6,13))
f.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
f.savefig('figure-1.png',dpi=220)
