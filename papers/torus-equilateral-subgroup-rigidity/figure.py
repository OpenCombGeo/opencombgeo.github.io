"""Generate the illustrative frequency-support diagram."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig, ax = plt.subplots(figsize=(7.1,1.48))
ax.set_xlim(0,17); ax.set_ylim(-.9,1.9); ax.axis('off')
for i in range(16):
    low=i<10
    ax.add_patch(Rectangle((i+.6,.2),.82,.74,
                          facecolor='#b4ded0' if low else '#f7d8ac',
                          edgecolor='#216653' if low else '#98601c',linewidth=.75))
ax.plot([.6,.6,10.42,10.42],[.1,-.12,-.12,.1],color='#216653',linewidth=.9)
ax.plot([10.6,10.6,16.42,16.42],[.1,-.12,-.12,.1],color='#98601c',linewidth=.9)
ax.text(5.5,-.35,'Hit by low harmonics',ha='center',color='#216653',fontsize=11)
ax.text(13.5,-.35,'High-frequency tail only',ha='center',color='#98601c',fontsize=11)
ax.text(5.5,1.15,r'$|L|\geq(M-1)/2$',ha='center',fontsize=12)
ax.text(13.5,1.15,r'$|H\setminus(L\cup\{0\})|\leq(M-1)/2$',ha='center',fontsize=12)
fig.subplots_adjust(left=.01,right=.99,top=.96,bottom=.02)
fig.savefig('figure-1.png',dpi=220,facecolor='white')
