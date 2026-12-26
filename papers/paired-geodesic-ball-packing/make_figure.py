from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
plt.rcParams['pdf.fonttype']=42
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6,2.4))
for x,col,ls,fill in [(0,'#004646','-',True),(2,'#777777','--',False),(2.6,'#004646','-',False)]:
    ax.add_patch(Circle((x,0),1,facecolor='#e5eeee' if fill else 'none',edgecolor=col,linewidth=1.5,linestyle=ls))
    ax.plot(x,0,'o',color=col,ms=4)
ax.text(0,.18,r'$v_j$',ha='center',color='#004646',fontsize=12)
ax.text(2,-.25,r'$v_i$',ha='center',color='#666666',fontsize=12)
ax.text(2.6,.18,r'$w_i$',ha='center',color='#004646',fontsize=12)
ax.annotate('',xy=(2.6,.46),xytext=(2,.46),arrowprops={'arrowstyle':'->','color':'#004646','lw':1.4})
for y,x,lab in [(-1.18,2,r'$2r$'),(-1.62,2.6,r'$>2r$')]:
    ax.annotate('',xy=(x,y),xytext=(0,y),arrowprops={'arrowstyle':'<->','color':'black','lw':1})
    ax.text(x/2,y-.12,lab,ha='center',va='top',fontsize=11)
ax.set_aspect('equal'); ax.set_xlim(-1.16,3.8);ax.set_ylim(-1.96,1.12);ax.axis('off')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight');fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight');plt.close(fig)
