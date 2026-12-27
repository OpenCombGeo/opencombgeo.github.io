"""Generate the schematic shared by paper and reading edition."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
import numpy as np
p=Path(__file__).resolve().parent
fig, (a,b)=plt.subplots(1,2,figsize=(8.0,2.85),gridspec_kw={'width_ratios':[1,1.3]})
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.9,wspace=.2)
a.set_aspect('equal')
H=1.5
a.add_patch(Rectangle((-H,-1),2*H,2,fc='#e9f2f1',ec='#326d67',lw=1.2,zorder=1))
a.plot([-H,H],[0,0],color='#4a877f',lw=1,ls='--',zorder=2)
a.plot([0,0],[-1,1],color='#4a877f',lw=1,ls='--',zorder=2)
poly=np.array([[H,0],[.85,.58],[.18,1],[-.18,1],[-.85,.58],[-H,0],[-.85,-.58],[-.18,-1],[.18,-1],[.85,-.58]])
a.add_patch(Polygon(poly,closed=True,facecolor='#f6dcb1',edgecolor='#96702b',lw=1.5,alpha=.72,zorder=3))
a.add_patch(Rectangle((-H/2,-.5),H,1,fc='none',ec='#385b55',ls=':',lw=1.5,zorder=4))
a.annotate('$K$',xy=(.98,.25),xytext=(1.61,.64),arrowprops={'arrowstyle':'-','color':'#96702b'},fontsize=11,color='#77551e')
a.text(-H-.02,1.1,'$Q$',color='#326d67',fontsize=12,ha='left')
a.text(0,-.17,'$Q/2$',ha='center',fontsize=11,color='#385b55')
a.set(xlim=(-1.8,1.88),ylim=(-1.16,1.29));a.axis('off')
b.set(xlim=(-.2,4.2),ylim=(-.15,2.75));b.axis('off')
coords=dict(zip('ABCX',[.5,1.3,2.1,2.9]))
for row,order in [(2.25,'ABCX'),(1.48,'BXAC')]:
    b.plot([.11,3.55],[row,row],color='#b4c6c3',lw=1.2)
    for x,label in zip([.5,1.3,2.1,2.9],order):
        b.text(x,row,label,ha='center',va='center',fontsize=12,color='#214942',
               bbox=dict(boxstyle='round,pad=.27',fc='#ecf4f3',ec='#4a877f',lw=1))
b.text(.0,2.64,'Two representatives',fontsize=10,color='#214942')
b.text(.0,1.02,'Disagreement graph',fontsize=10,color='#214942')
for x,label in zip([.5,1.3,2.1,2.9],'BAXC'):
    if x<2.9:b.plot([x,x+.8],[.49,.49],color='#9a6f2c',lw=2,zorder=1)
    b.text(x,.49,label,ha='center',va='center',fontsize=12,zorder=2,color='#755522',
           bbox=dict(boxstyle='circle,pad=.21',fc='#f9e6c6',ec='#96702b',lw=1))
for ext in ('pdf','png'):fig.savefig(p/f'figure-1.{ext}',dpi=190,facecolor='white',bbox_inches='tight')
