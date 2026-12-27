"""Illustrate the exact limiting labels and constructive unit-edge incidences."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from verify_example import layers,b
p=Path(__file__).resolve().parent
labels,old_edges,edges=layers()
t=[float(q[0]) for q in labels]
y=[float(b(q)) for q in labels]
old='#245c84'; new='#c25b22'; dark='#172b36'; faint='#7b8b92'
fig,axs=plt.subplots(1,2,figsize=(8.8,3.8),gridspec_kw={'width_ratios':[1.18,1]})
ax=axs[0]
ax.plot(t,y,color=faint,lw=1.1,zorder=1)
ss=np.linspace(t[3],7,250)
ax.plot(ss,49/2-7*ss-ss**2/2,color=new,linestyle='--',lw=1.8,zorder=2)
ax.scatter(t[:3],y[:3],color=old,s=35,zorder=4)
ax.scatter(t[3:6],y[3:6],color=new,s=35,zorder=4)
ax.scatter([t[6]],[y[6]],facecolor='white',edgecolor=new,marker='D',linewidth=1.8,s=53,zorder=5)
for i,(x,yy) in enumerate(zip(t,y)):
    if i<3:continue
    shifts={3:(-8,8),4:(15,3),5:(15,-7),6:(-14,4)}
    ax.annotate(str(i+1),(x,yy),xytext=shifts[i],textcoords='offset points',color=dark,fontsize=9)
ia=ax.inset_axes([.12,.13,.38,.28])
ia.plot(t[:3],y[:3],color=faint,lw=.8);ia.scatter(t[:3],y[:3],color=old,s=20)
for i in range(3):ia.annotate(str(i+1),(t[i],y[i]),xytext=(0,5),textcoords='offset points',ha='center',color=dark,fontsize=8)
ia.set_xticks([]);ia.set_yticks([]);ia.set_xlim(-.18,1.18);ia.set_ylim(-1.25,.25)
for s in ia.spines.values():s.set_color('#afbec6')
ia.set_title('Old labels',fontsize=8,pad=1)
ax.set(xlabel=r'$t$',ylabel=r'$b$',title='(a) Strict concave model chain')
ax.set_xlim(-.4,7.7);ax.set_ylim(-53,3)
ax.grid(alpha=.15)
ax.spines[['top','right']].set_visible(False)
ax=axs[1]
for i,j in sorted(edges):
    color=old if (i,j) in old_edges else new
    ax.plot([0,1],[i,j],color=color,lw=1.15,alpha=.72 if (i,j)!=(6,6) else 1,zorder=1)
for x,side in [(0,'+'),(1,'−')]:
    ax.scatter([x]*3,range(3),color=old,zorder=3,s=34)
    ax.scatter([x]*3,range(3,6),color=new,zorder=3,s=34)
    ax.scatter([x],[6],facecolor='white',edgecolor=new,marker='D',linewidth=1.8,zorder=4,s=52)
    for i in range(7):
        ax.text(x+(-.09 if x==0 else .09),i,f'{side}{i+1}',ha='right' if x==0 else 'left',va='center',fontsize=9,color=dark)
ax.set_title('(b) Constructive edge incidences')
ax.set_xlim(-.38,1.38);ax.set_ylim(-.35,6.35);ax.axis('off')
fig.subplots_adjust(left=.075,right=.995,bottom=.15,top=.88,wspace=.2)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
