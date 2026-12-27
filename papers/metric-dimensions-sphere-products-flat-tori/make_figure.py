import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.ticker import FixedLocator
blue='#355c75'; red='#b25445'; orange='#bd8039'
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,3.3),gridspec_kw={'width_ratios':[1,1]})
a.add_patch(Rectangle((0,0),1,1,fill=False,edgecolor='#777',lw=1.1))
for x,y in [(0,0),(1/3,0),(2/3,0),(0,1/4)]:
    a.scatter([x],[y],c=blue,s=39,zorder=4,clip_on=False)
a.plot([0,2/3],[0,0],lw=1.7,color=blue,zorder=2)
a.plot([0,0],[0,1/4],lw=1.7,color=blue,zorder=2)
# Faint continuation dots signal the identified copies on opposite edges.
for x,y in [(1,0),(0,1),(1,1),(1/3,1),(2/3,1),(1,1/4)]:
    a.scatter([x],[y],facecolor='white',edgecolor=blue,s=25,zorder=3,clip_on=False,alpha=.55)
a.set_xlim(-.09,1.08);a.set_ylim(-.09,1.08);a.set_aspect('equal')
a.set_xticks([0,1/3,2/3,1],['0','1/3','2/3','1'],fontsize=8)
a.set_yticks([0,1/4,1],['0','1/4','1'],fontsize=8)
a.set_xlabel('First circle coordinate',fontsize=9);a.set_ylabel('Second circle coordinate',fontsize=9)
a.set_title('A four-landmark basis',fontsize=11)
a.spines[:].set_visible(False);a.tick_params(length=0,pad=1)
b.add_patch(Rectangle((-.5,-.5),1,1,fill=False,edgecolor='#777',lw=1.1))
for x in [1/6,-1/3]:
    for y in [1/6,-1/3]:
        v=np.array([x,y]);h=np.array([-y,x]);h*=.11/np.linalg.norm(h)
        b.plot([0,x],[0,y],linestyle=':',lw=1.4,color='#b5b5b5')
        b.plot([x-h[0],x+h[0]],[y-h[1],y+h[1]],lw=2.2,color=orange,zorder=2)
        b.scatter([x],[y],c=blue,s=34,zorder=4)
b.scatter([0,1/3],[0,1/3],c=red,s=36,zorder=4)
b.text(.024,-.025,'0',fontsize=9,color=red,ha='left',va='top')
b.text(1/3+.028,1/3+.023,'t',fontsize=9,color=red,ha='left',va='bottom')
b.set_xlim(-.58,.58);b.set_ylim(-.58,.58);b.set_aspect('equal');b.set_xticks([-.5,0,.5],['−1/2','0','1/2'],fontsize=8);b.set_yticks([-.5,0,.5],['−1/2','0','1/2'],fontsize=8)
b.spines[:].set_visible(False);b.tick_params(length=0,pad=1)
b.set_title('Halfpoints and bisector tangents',fontsize=11)
fig.tight_layout(pad=1.0,w_pad=2.2)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

