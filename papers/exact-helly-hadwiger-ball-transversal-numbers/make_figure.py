"""Reproduce the two-transversal illustration and the obstruction-overlap diagram."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[1.4,1]},layout='constrained')
ax=axs[0]
ax.set_aspect('equal')
ax.axis('off')
ax.set_xlim(-6.43,6.43);ax.set_ylim(-2.51,2.48)
for x,y,s in [(-5,0,'A'),(0,1.002,'X'),(0,-1.002,'Y'),(5,0,'D')]:
 ax.add_patch(Circle((x,y),1,ec='#566571',fc='#edf2f2',linewidth=1,zorder=1))
 if x: yt=.42 if x<0 else -.42
 else: yt=y+(.17 if y>0 else -.19)
 ax.text(x,yt,s,ha='center',va='center',size=9.8,color='#23313b',zorder=4)
for m,col,ls in [(math.tan(math.pi/18),'#0c6264','-'),(-math.tan(math.pi/18),'#995735','--')]:
 ax.plot([-6.25,6.25],[-6.25*m,6.25*m],color=col,linewidth=1.5,ls=ls,zorder=3)
 ax.annotate('',xy=(6.25,6.25*m),xytext=(5.65,5.65*m),arrowprops=dict(arrowstyle='->',color=col,lw=1.1))
ax.set_title('One pair changes order',fontsize=11,color='#193339',pad=2)
ax=axs[1];ax.set_aspect('equal');ax.axis('off');ax.set_xlim(-2.22,2.22);ax.set_ylim(-1.50,1.46)
for x,color,face in [(-.68,'#0c6264','#dbecee'),(.68,'#995735','#f5e8e0')]:
 ax.add_patch(Ellipse((x,0),2.64,1.79,facecolor=face,edgecolor=color,alpha=.72,linewidth=1.2))
ax.text(-1.14,.20,r'$B_+$',ha='center',fontsize=13,color='#0c6264')
ax.text(1.14,.20,r'$B_-$',ha='center',fontsize=13,color='#864829')
ax.text(-1.10,-.23,r'$\leq h$',ha='center',fontsize=10,color='#29404a')
ax.text(1.10,-.23,r'$\leq h$',ha='center',fontsize=10,color='#29404a')
ax.scatter([0,0],[.22,-.23],s=13,color='#263942',zorder=5)
ax.text(.105,.22,'X',va='center',fontsize=8.5);ax.text(.105,-.23,'Y',va='center',fontsize=8.5)
ax.text(0,-1.23,r'$|B_+\cup B_-|\leq 2h-2$',ha='center',va='center',fontsize=11,color='#263942')
ax.set_title('Two ordered obstructions',fontsize=11,color='#193339',pad=2)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'A switched pair and the overlap of two obstructions','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
