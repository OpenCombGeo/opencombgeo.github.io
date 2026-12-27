"""Reproduce the explanatory card illustration (not a metric embedding)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,3.55),layout='constrained')
ax.set_xlim(0,7);ax.set_ylim(-.2,3.5);ax.set_aspect('equal')
colors=['#2d6c6d','#9e6549','#576b8c']
for x,label,c in zip([1.62,3.5,5.38],[r'$B_1$',r'$B_2$',r'$B_3$'],colors):
    ax.add_patch(Ellipse((x,2.38),2.65,1.66,edgecolor=c,facecolor=c,alpha=.14,lw=2))
    ax.add_patch(Ellipse((x,2.38),2.65,1.66,edgecolor=c,fill=False,lw=1.6))
    ax.text(x,3.11,label,color=c,fontsize=13,ha='center')
    ax.scatter([x],[2.12],s=22,color=c,zorder=3)
    ax.text(x,1.89,r'$c_'+str([1.62,3.5,5.38].index(x)+1)+'$',ha='center',color=c,fontsize=11)
for x,label in [(2.56,r'$w_{12}$'),(4.44,r'$w_{23}$')]:
    ax.scatter([x],[2.47],s=28,c='#23343b',zorder=3)
    ax.text(x,2.68,label,ha='center',fontsize=11,color='#23343b')
# The graph consists exactly of intersections at shared edge witnesses.
ax.plot([1.62,3.5,5.38],[.53,.53,.53],color='#41565a',lw=1.5,zorder=1)
ax.scatter([1.62,3.5,5.38],[.53,.53,.53],s=100,color=colors,edgecolor='white',linewidth=.8,zorder=2)
for i,x in enumerate([1.62,3.5,5.38],1):
    ax.text(x,.19,str(i),ha='center',fontsize=11,color='#344344')
ax.text(3.5,-.05,'Intersection graph',ha='center',color='#344344',fontsize=10)
ax.set_title('Schematic: shared witnesses and private centers',loc='center',color='#23343b',fontsize=14,pad=6)
ax.axis('off')
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Actual ball intersections: schematic incidence example'})
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Actual ball intersections: schematic incidence example','CreationDate':None,'ModDate':None})
