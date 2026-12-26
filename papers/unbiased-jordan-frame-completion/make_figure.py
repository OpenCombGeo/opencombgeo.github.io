from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(7.1, 2.7))
ax.set(xlim=(-.45, 27.45), ylim=(-1.4, 3.2))
ax.axis('off')
ax.text(13.5, 2.95, r'$\dim V=27\quad(r=4,\ \delta=4)$',
        ha='center', va='center', fontsize=13, color='#243c3b')
for i in range(9):
    x=3*i
    missing=(i==8)
    ax.add_patch(Rectangle((x+.05,.5),2.9,1.35,
        fc=('#c4e3d8' if missing else '#edf2f2'),
        ec=('#267363' if missing else '#a7b8b8'),
        lw=1.6 if missing else .8))
    ax.text(x+1.5,1.35, r'$W$' if missing else rf'$D_{i+1}$',
            ha='center', va='center', fontsize=12,
            color='#125d50' if missing else '#324a4a',fontweight='bold' if missing else 'normal')
    ax.text(x+1.5,.87,'3',ha='center',va='center',fontsize=9,color='#627676')
# Dimensional braces drawn as brackets below the bar.
ax.plot([0,0,24,24],[.31,.1,.1,.31],color='#718888',lw=.8)
ax.plot([24,24,27,27],[.31,.1,.1,.31],color='#267363',lw=1.05)
ax.text(12,-.15,'Eight given frame spaces',ha='center',va='top',fontsize=10,color='#324a4a')
ax.text(25.5,-.15,'Forced frame',ha='center',va='top',fontsize=9,color='#125d50')
ax.text(12,-.92,r'$\sum_{i=1}^{8}\operatorname{tr}_{D_i}A_x=4\|x\|^2$',
        ha='center',va='center',fontsize=10,color='#324a4a')
ax.text(25.5,-.92,r'$\operatorname{tr}_{W}A_x=0$',
        ha='center',va='center',fontsize=9.4,color='#125d50')
ax.text(13.5,2.3,r'$x\in W:\quad \operatorname{tr}_{V}A_x=4\|x\|^2$',
        ha='center',va='center',fontsize=11,color='#425e5c')
fig.subplots_adjust(left=.025,right=.975,bottom=.06,top=.96)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
