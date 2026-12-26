from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
from itertools import product
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.8,2.65),gridspec_kw={'width_ratios':[1,1.05]})
teal='#004646'; ochre='#9c672f'; gray='#9b9b9b'
def v(x):
 x=np.asarray(x); return np.stack((.90*x[...,0]-.62*x[...,1],.17*x[...,0]+.37*x[...,1]+.99*x[...,2]),axis=-1)
ax=axs[0]
for pts,c in [(np.array([[0,-.8,-.4],[0,.8,-.4],[0,.8,.9],[0,-.8,.9]]),teal),(np.array([[-.8,0,-.4],[.8,0,-.4],[.8,0,.9],[-.8,0,.9]]),ochre)]:
 ax.add_patch(Polygon(v(pts),closed=True,facecolor=c,edgecolor=c,alpha=.16,lw=1.2))
 ax.plot(*v(np.vstack([pts,pts[0]])).T,color=c,lw=1.05)
ax.plot(*v([[0,0,-.66],[0,0,1.22]]).T,color='#222222',lw=1.8,zorder=4)
ax.text(-.58,.91,r'$E_1$',color=teal,fontsize=12,ha='center')
ax.text(.73,.88,r'$E_2$',color=ochre,fontsize=12,ha='center')
ax.text(.08,1.19,r'$L$',fontsize=12)
ax.set_xlim(-1.02,1.02);ax.set_ylim(-.86,1.39)
ax.set_aspect('equal');ax.axis('off');ax.set_title('(a) Normal planes',fontsize=11,pad=3)
ax=axs[1]
# wireframe of unit cube
for p in product([0,1],repeat=3):
 for t in range(3):
  if p[t]==0:
   q=list(p);q[t]=1
   ax.plot(*v([p,q]).T,color=gray,lw=.85,zorder=1)
# lower face edges parallel to x axis
for y in [0,1]:
 ax.plot(*v([[0,y,0],[1,y,0]]).T,color=teal,lw=3.1,solid_capstyle='round',zorder=4)
# upper face edges parallel to y axis
for x in [0,1]:
 ax.plot(*v([[x,0,1],[x,1,1]]).T,color=ochre,lw=3.1,solid_capstyle='round',zorder=4)
ax.text(-.63,.18,r'$S_1,S_2$',color=teal,fontsize=10,ha='right')
ax.text(.96,1.36,r'$S_3,S_4$',color=ochre,fontsize=10,ha='left')
ax.set_xlim(-1.15,1.43);ax.set_ylim(-.25,1.73);ax.set_aspect('equal');ax.axis('off')
ax.set_title('(b) Segments in the quotient',fontsize=11,pad=3)
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.02,wspace=.10)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})

