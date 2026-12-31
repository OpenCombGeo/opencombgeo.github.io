"""Illustrate the common ranges of a growing block; not a computational certificate."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(9,4.7))
ax.axis('off'); ax.set(xlim=(-1.5,10.45),ylim=(-.95,4.95))
colors=['#1b7785','#b55b33','#72559a','#8e7c2d']
rows=[{0,1,2},{0,1,3},{0,2,3},{0,2}]
def node(x,y,hits):
 ax.add_patch(FancyBboxPatch((x-.83,y-.26),1.66,.52,boxstyle='round,pad=0.025,rounding_size=0.09',fc='#f0f4f6',ec='#bbcdd4',lw=.8,zorder=3))
 for i,col in enumerate(colors):
  ax.scatter(x-.57+.38*i,y,s=72,color=col if i in hits else '#d7e1e6',zorder=4)
def lines(x,y,y1,y2):
 for t in (y1,y2):
  ax.plot([x+.83,x+1.6,x+1.6,x+2.67],[t,t,y,y],c='#74949f',lw=1.5,zorder=1)
for i,h in enumerate(rows):
 node(.65,3.2-i,h);ax.text(-.5,3.2-i,'$v_'+str(i+1)+'$',ha='right',va='center',color='#17394b',fontsize=12)
for i in [0,1]:
 node(4.15,2.7-2*i,rows[2*i]&rows[2*i+1]);lines(.65,2.7-2*i,3.2-2*i,2.2-2*i)
node(7.65,1.7,set.intersection(*rows));lines(4.15,1.7,2.7,.7)
for x,t in [(.65,'Vertices'),(4.15,'Pairs'),(7.65,'Four vertices')]:
 ax.text(x,3.95,t,va='center',ha='center',color='#17394b',fontsize=13,weight='bold')
for i,col in enumerate(colors):
 ax.scatter(-.58+2.55*i,-.56,s=65,color=col); ax.text(-.31+2.55*i,-.56,'Range '+str(i+1),va='center',fontsize=10,color='#28485b')
ax.text(4.15,4.62,'Which ranges contain the entire block?',ha='center',va='center',fontsize=15,weight='bold',color='#17394b')
fig.tight_layout(pad=.5)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=160,metadata={'Software':'OpenCombGeo'})
