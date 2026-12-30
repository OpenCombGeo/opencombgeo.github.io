"""Deterministic schematic, mathematical illustration only."""
import datetime
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8,2.7),layout='constrained')
colors=['#446f8b','#569b7b','#a56c48','#8b79ae','#4997b1','#b37e97']
for i in range(3):
    y=2-i
    start=3*(i+1)
    ax.add_patch(Rectangle((0,y-.27),start,.54,facecolor=colors[i],edgecolor='none'))
    ax.add_patch(Rectangle((start,y-.27),2,.54,facecolor='white',edgecolor='#999999',linestyle='--',linewidth=1))
    ax.add_patch(Rectangle((start+2,y-.27),14-start-2,.54,facecolor=colors[i+3],edgecolor='none'))
    ax.text(start/2,y,fr'$a_{i+1}$',ha='center',va='center',color='white',fontsize=12)
    ax.text((start+2+14)/2,y,fr'$c_{i+1}$',ha='center',va='center',color='white',fontsize=12)
    ax.annotate('',xy=(start+2,y+.46),xytext=(start,y+.46),arrowprops={'arrowstyle':'<->','linewidth':.9,'color':'#555555'})
    ax.text(start+1,y+.52,'2',ha='center',va='bottom',fontsize=9,color='#555555')
ax.set_yticks([2,1,0],['slot 1','slot 2','slot 3']);ax.set_xticks([0,3,5,6,8,9,11,14]);ax.set_xticklabels(['$bB$','+3','+5','+6','+8','+9','+11',''])
ax.set_xlim(0,14);ax.set_ylim(-.5,2.82);ax.set_xlabel('Height along strip');ax.spines[['left','right','top']].set_visible(False);ax.tick_params(axis='y',length=0);ax.tick_params(axis='x',labelsize=9)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime.datetime(2026,12,30,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,30,tzinfo=datetime.timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
