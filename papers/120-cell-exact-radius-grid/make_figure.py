from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

p=Path(__file__).resolve().parent
plt.rcParams.update({
 'font.family':'DejaVu Serif','font.size':10,
 'mathtext.fontset':'dejavuserif','pdf.fonttype':42,
})
# These are schematic orbit labels, not a particular numerical vertex.
labels=[['A_0','A_1','A_1','A_1','A_1']]
for i in range(1,5):
    labels.append(['B_0']+['B_1' if j==i else 'B_2' for j in range(1,5)])
colors={'A_0':'#116d69','A_1':'#a9d8d1',
        'B_0':'#36688d','B_1':'#a95627','B_2':'#e5e9ec'}
dark={'A_0','B_0','B_1'}
fig,ax=plt.subplots(figsize=(6.1,3.3))
for i,row in enumerate(labels):
    for j,key in enumerate(row):
        y=4-i
        ax.add_patch(Rectangle((j+.05,y+.04),.88,.89,facecolor=colors[key],
                               edgecolor='white',linewidth=.65))
        ax.text(j+.49,y+.485,'$'+key+'$',ha='center',va='center',
                color='white' if key in dark else '#253e43',fontsize=12)
    ax.text(-.18,4-i+.46,rf'$i={i+1}$',ha='right',va='center',color='#525d64')
for j in range(5):
    ax.text(j+.49,5.08,rf'$j={j+1}$',ha='center',va='bottom',color='#525d64')
ax.text(5.15,4.49,r'$Y_A:\ 1+4$',ha='left',va='center',color='#116d69')
ax.text(5.15,2.0,r'$Y_B:\ 1+1+3$',ha='left',va='center',color='#36688d')
ax.plot([4.99,5.08,5.08,4.99],[.05,.05,3.95,3.95],color='#36688d',lw=.8)
ax.set(xlim=(-1.0,7.15),ylim=(-.05,5.5),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
