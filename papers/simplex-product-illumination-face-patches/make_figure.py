"""Four triangular faces, in a common scale, with their actual 1/21 patches."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(6.3,1.76))
ax=fig.add_axes([0,0,1,1])
ax.set(aspect='equal',xlim=(-.19,5.53),ylim=(-.31,1.12));ax.axis('off')
ink='#25394b'
for j,S in enumerate([(1,2,3),(1,2,4),(1,3,4),(2,3,4)]):
    P=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])+[j*1.44,0]
    c=P.mean(axis=0)
    color,fill=('#007571','#EDF8F6') if min(S)==1 else ('#BA4917','#FFF2E8')
    ax.add_patch(Polygon(P,facecolor=fill,edgecolor=ink,lw=1))
    for i,x in zip(S,P):
        ax.plot(*np.stack([x,c+(c-x)/2]).T,lw=.6,ls=(0,(2,2)),color='#99a9b5')
        y=x+(x-c)*.205
        ax.text(*y,str(i),ha='center',va='center',fontsize=10,color=color if i==min(S) else ink,weight='bold' if i==min(S) else 'normal')
    ax.add_patch(Polygon(c+(P-c)/21,facecolor=color,edgecolor='none',zorder=4))
    ax.text(c[0],-.208,'label '+str(min(S)),ha='center',va='center',fontsize=9,color=color,weight='bold')
for ext in ['png','pdf']:
    fig.savefig('figure-1.'+ext,dpi=300)
