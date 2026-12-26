from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig, ax = plt.subplots(figsize=(7.1,2.1))
for x, name, color in [(-2.2,r'$B_-$','#325f87'),(2.2,r'$B_+$','#a56037')]:
    ax.add_patch(Rectangle((x-.23,-.52),.46,1.04,facecolor=color,alpha=.16,edgecolor=color,lw=1.4))
    ax.plot([x-.23,x-.23,x+.23,x+.23,x-.23],[-.52,.52,.52,-.52,-.52],color=color,lw=1.3)
    ax.plot(x,0,'o',color=color,ms=3)
    ax.text(x,.77,name,ha='center',va='center',color=color,fontsize=12)
    ax.plot([x-.23,x-.23],[-.57,-.82],color='#777',lw=.8)
    ax.plot([x+.23,x+.23],[-.57,-.82],color='#777',lw=.8)
    ax.annotate('',xy=(x+.23,-.76),xytext=(x-.23,-.76),arrowprops=dict(arrowstyle='<->',color='#333',lw=1))
    ax.text(x,-1.03,r"$\eta'/4$",ha='center',va='center')
ax.annotate('',xy=(2.76,.52),xytext=(2.76,-.52),arrowprops=dict(arrowstyle='<->',color='#333',lw=1))
ax.plot([2.46,2.84],[.52,.52],color='#777',lw=.8)
ax.plot([2.46,2.84],[-.52,-.52],color='#777',lw=.8)
ax.text(2.85,0,r"$2b(\eta')^{1/M}$",va='center',ha='left')
ax.plot([-2.2,2.2],[0,0],color='#777',lw=.8,ls='--')
ax.annotate('',xy=(2.01,-.44),xytext=(-2.01,-.44),arrowprops=dict(arrowstyle='<->',color='#333',lw=1))
ax.text(0,-.61,r'near-antipodal distances',ha='center',va='top',fontsize=10)
ax.annotate('',xy=(.68,.37),xytext=(-.18,.37),arrowprops=dict(arrowstyle='->',color='#333',lw=1.1))
ax.text(.76,.37,r'$v$',ha='left',va='center',fontsize=12)
ax.set_xlim(-2.7,4.33);ax.set_ylim(-1.3,1.05);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':stamp,'ModDate':stamp})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
