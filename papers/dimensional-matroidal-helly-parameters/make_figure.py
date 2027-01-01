import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.lines import Line2D
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'pdf.fonttype':42})
fig, ax = plt.subplots(figsize=(7.8,2.1))
ax.set(xlim=(0,12),ylim=(0,3.0))
ax.axis('off')
ax.add_patch(FancyBboxPatch((.35,.35),7.15,2.3,boxstyle='round,pad=.07',facecolor='#e9f2f0',edgecolor='#4d7b78',lw=1.3,linestyle='--'))
ax.text(.58,2.4,r'Edges contained in $U=\{1,2,3,4\}$',color='#285b57',fontsize=12,weight='medium')
nodes=[(2.1,1.28,r'$\{1,2,3\}$'),(5.55,1.28,r'$\{1,2,4\}$'),(9.95,1.28,r'$\{1,4,5\}$')]
for x,y,t in nodes:
    ax.add_patch(FancyBboxPatch((x-.98,y-.31),1.96,.62,boxstyle='round,pad=.08',facecolor='white',edgecolor='#324957',lw=1.5))
    ax.text(x,y,t,ha='center',va='center',fontsize=15)
ax.plot([3.17,4.46],[1.28,1.28],color='#324957',lw=1.5)
ax.plot([6.63,8.86],[1.28,1.28],color='#ad562e',lw=1.5,ls='--')
ax.text(7.76,1.53,'forbidden',ha='center',color='#a34b29',fontsize=11)
ax.text(9.95,2.4,'Outside edge',ha='center',fontsize=12,color='#324957')
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
