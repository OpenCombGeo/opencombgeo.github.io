"""Schematic graph and its convergent tails, not geometric coordinates."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif','pdf.fonttype':42,'ps.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,2.7))
ax.set_xlim(-.5,10.5);ax.set_ylim(-.9,3.8);ax.axis('off')
edge='#355f64';upper='#596f93';lower='#c77840';grey='#888'
px=[2,4,6,8];qx=[3,5,7]
for a,b in zip(px[:-1],px[1:]):
    mid=(a+b)/2
    ax.plot([a,mid,b],[2.65,.95,2.65],color=edge,lw=1.35,zorder=1)
ax.scatter(px,[2.65]*4,s=52,c=upper,zorder=3)
ax.scatter(qx,[.95]*3,s=52,c=lower,zorder=3)
for x,t in zip(px,[r'$P_{-1}$',r'$P_0$',r'$P_1$',r'$P_2$']):
    ax.text(x,2.98,t,ha='center',va='bottom')
for x,t in zip(qx,[r'$Q_{-1}$',r'$Q_0$',r'$Q_1$']):
    ax.text(x,1.28,t,ha='center',va='bottom')
ax.scatter([.35,9.65],[1.8,1.8],s=75,c='#3a565a',zorder=4)
ax.text(.35,2.1,r'$E_+$',ha='center');ax.text(9.65,2.1,r'$E_-$',ha='center')
ax.add_patch(FancyArrowPatch((2,2.65),(.55,1.95),arrowstyle='-|>',mutation_scale=12,color=grey,lw=1,linestyle='--',connectionstyle='arc3,rad=.08'))
ax.add_patch(FancyArrowPatch((8,2.65),(9.45,1.95),arrowstyle='-|>',mutation_scale=12,color=grey,lw=1,linestyle='--',connectionstyle='arc3,rad=-.08'))
ax.add_patch(FancyArrowPatch((3,.95),(9.45,1.65),arrowstyle='-|>',mutation_scale=11,color=grey,lw=.95,linestyle='--',connectionstyle='arc3,rad=.30'))
ax.add_patch(FancyArrowPatch((7,.95),(.55,1.65),arrowstyle='-|>',mutation_scale=11,color=grey,lw=.95,linestyle='--',connectionstyle='arc3,rad=-.30'))
ax.add_patch(FancyArrowPatch((.35,1.8),(9.65,1.8),arrowstyle='-',color=edge,lw=1.3,connectionstyle='arc3,rad=.36'))
ax.text(5,-.4,'endpoint diameter edge',ha='center',va='top',color=edge,fontsize=9)
ax.text(1.48,2.85,r'$\cdots$',ha='center');ax.text(8.52,2.85,r'$\cdots$',ha='center')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Creator':'OpenCombGeo figure','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
