from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from itertools import product, combinations

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'pdf.fonttype':42})
fig, axes = plt.subplots(1,2,figsize=(8.5,3.8),gridspec_kw={'width_ratios':[1,1.3]})
ax=axes[0]
v=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
e=.4
def xy(weights): return np.array(weights)@v
for i in range(3):
    verts=[]
    for j in range(3):
        q=np.zeros(3);q[i]=e;q[j]+=1-e;verts.append(xy(q))
    ax.add_patch(Polygon(verts,closed=True,facecolor='#8abeb8',alpha=.29,edgecolor='#4f887f',linewidth=1.1))
r=[]
for i in range(3):
    q=np.full(3,e);q[i]=1-2*e;r.append(xy(q))
ax.add_patch(Polygon(r,closed=True,facecolor='#207a71',edgecolor='#004646',linewidth=1.4))
ax.add_patch(Polygon(v,closed=True,facecolor='none',edgecolor='#253846',linewidth=1.6))
ax.text(.5,.32,'R',color='white',ha='center',va='center',fontsize=12,weight='bold')
for i,name in enumerate([r'$e_1$',r'$e_2$',r'$e_3$']):
    offs=[(-.065,-.055),(.065,-.055),(0,.045)][i]
    ax.text(v[i,0]+offs[0],v[i,1]+offs[1],name,ha='center',va='center')
ax.set_title(r'One facet: $\varepsilon=2/5$',fontsize=11,pad=12)
ax.set_xlim(-.12,1.12);ax.set_ylim(-.12,1);ax.set_aspect('equal');ax.axis('off')
ax=axes[1]
# Four independent classes: same first two bits, arbitrary third bit.
palette=['#207a71','#dc8b37','#6d6c9d','#ca5864']
for j,(u,vv) in enumerate(product([0,1],repeat=2)):
    x=j*1.05
    for k in [0,1]:
        y=.36-.72*k
        ax.scatter(x,y,s=490,c=palette[j],edgecolors='white',lw=1.4,zorder=3)
        ax.text(x,y,f'{u}{vv}{k}',ha='center',va='center',color='white',fontsize=9,zorder=4)
    ax.plot([x,x],[-.05,.05],lw=1.2,color=palette[j],ls=':',alpha=.7)
    ax.text(x,-.78,f'{u}{vv}*',ha='center',fontsize=10,color='#3f525a')
ax.set_title(r'Four independent sign classes in $G_3$',fontsize=11,pad=12)
ax.text(1.575,-1.08,'Fix the first two bits',ha='center',fontsize=9,color='#3f525a')
ax.set_xlim(-.48,3.64);ax.set_ylim(-1.22,.91);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.035,right=.97,bottom=.07,top=.87,wspace=.13)
fig.savefig(out/'figure-1.png',dpi=180,facecolor='white')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},facecolor='white')

