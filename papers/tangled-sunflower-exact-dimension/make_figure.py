"""Illustrate the sharp matched-capacity example for d=s=2."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Rectangle
D=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(6,3.8))
lim=2.65
ax.add_patch(Rectangle((-lim,-lim),lim,lim,color='#81a6cb',alpha=.29,linewidth=0))
ax.add_patch(Polygon([(-lim,lim),(lim,lim),(lim,-lim)],closed=True,color='#e6ac62',alpha=.24,linewidth=0))
ax.axvline(0,color='#376f9c',ls='--',lw=1.6); ax.axhline(0,color='#376f9c',ls='--',lw=1.6)
x=np.array([-lim,lim]); ax.plot(x,-x,ls='--',color='#b07526',lw=1.6)
ax.scatter([2,-1,-1],[-1,2,-1],c=['#376f9c','#376f9c','#b07526'],edgecolors='white',linewidths=.8,s=62,zorder=4)
ax.annotate(r'$p_1=(2,-1)$',xy=(2,-1),xytext=(.73,-.37),arrowprops={'arrowstyle':'-','color':'#555','lw':.7},fontsize=9)
ax.annotate(r'$p_2=(-1,2)$',xy=(-1,2),xytext=(-2.48,1.02),arrowprops={'arrowstyle':'-','color':'#555','lw':.7},fontsize=9)
ax.annotate(r'$p_3=(-1,-1)$',xy=(-1,-1),xytext=(-2.48,-1.55),arrowprops={'arrowstyle':'-','color':'#555','lw':.7},fontsize=9)
ax.text(-2.39,-2.36,r'$C_1^*$',color='#245b87',fontsize=12,weight='bold')
ax.text(1.63,2.1,r'$C_2^*$',color='#9a5c1e',fontsize=12,weight='bold')
ax.text(.09,-2.4,r'$x=0$',color='#245b87',fontsize=9)
ax.text(1.7,.1,r'$y=0$',color='#245b87',fontsize=9)
ax.text(.65,-.58,r'$x+y=0$',rotation=-45,color='#9a5c1e',fontsize=9,ha='center',va='center',bbox={'boxstyle':'square,pad=.05','fc':'white','ec':'none','alpha':.68})
ax.set(xlim=(-lim,lim),ylim=(-lim,lim),aspect='equal',xticks=[],yticks=[])
for spine in ax.spines.values():spine.set_visible(False)
fig.tight_layout(pad=.45)
fig.savefig(D/'figure-1.pdf',metadata={'Title':'Sharp matched flexible sunflower capacity example'})
fig.savefig(D/'figure-1.png',dpi=180,metadata={'Title':'Sharp matched flexible sunflower capacity example'})
plt.close(fig)
