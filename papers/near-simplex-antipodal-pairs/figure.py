"""Illustrate the hub and component counting argument; no computation in proof."""
from pathlib import Path
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','svg.fonttype':'none'})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),layout='constrained')
hubs=np.array([[-.85,.78],[-.35,.78],[.35,.78],[.85,.78]])
low=np.array([[-1,-.38],[-.6,-.65],[0,-.8],[.6,-.65],[1,-.38]])
teal='#004646'; orange='#a55723'; gray='#a7b3b3'
def line(a,x,y,**kw): a.plot([x[0],y[0]],[x[1],y[1]],**kw)
for a in axs:
    a.scatter(hubs[:,0],hubs[:,1],s=75,color=orange,zorder=5)
    a.scatter(low[:,0],low[:,1],s=60,color=teal,zorder=5)
    a.set(xlim=(-1.27,1.27),ylim=(-1.08,1.12)); a.set_aspect('equal'); a.axis('off')
# H: all possible cross/hub edges except those explicitly drawn in G.
strict_hub={(0,1),(2,3)}; strict_cross={(2,2)}
for i,j in itertools.combinations(range(4),2):
    if (i,j) not in strict_hub: line(axs[0],hubs[i],hubs[j],color=gray,lw=.8,alpha=.75)
for i,j in itertools.product(range(4),range(5)):
    if (i,j) not in strict_cross: line(axs[0],hubs[i],low[j],color=gray,lw=.7,alpha=.68)
axs[0].set_title('Complement graph $H$')
for i,j in itertools.combinations(range(5),2): line(axs[1],low[i],low[j],color=teal,lw=1,alpha=.47)
for i,j in strict_hub: line(axs[1],hubs[i],hubs[j],color=orange,lw=2.2)
for i,j in strict_cross: line(axs[1],hubs[i],low[j],color=orange,lw=2.2)
axs[1].plot([-.85,-.35],[1.00,1.00],color=orange,lw=1)
axs[1].text(-.60,1.04,'Separate component',ha='center',va='bottom',fontsize=8,color=orange)
axs[1].set_title('Strict antipodal graph $G$')
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
