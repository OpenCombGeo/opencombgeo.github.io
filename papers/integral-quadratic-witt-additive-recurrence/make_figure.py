from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(8.3,3.8))
blue='#2563a6';rust='#aa5a36';green='#437b51';gray='#999999'
for ax in axes:
    ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
ax=axes[0]
ax.set_title('(a) Isotropic quotient',fontsize=12,pad=10)
xs=[.21,.50,.79]; colors=[blue,rust,green]
# A schematic of three fibers in each t-slice.
counts=[[1,2,1],[1,1,1],[1,1,2]]
for j,(x,col) in enumerate(zip(xs,colors)):
    ax.add_patch(FancyBboxPatch((x-.115,.32),.23,.56,boxstyle='round,pad=.015',
                                fc=col+'12',ec=col,lw=1.1))
    ax.text(x,.83,[r'$t=0$',r'$t=1$',r'$t=-1$'][j],ha='center',color=col,fontsize=11)
    for k,y in enumerate([.70,.57,.44]):
        ax.plot([x-.078,x+.078],[y,y],color=gray,lw=.7)
        dots=[x] if counts[j][k]==1 else [x-.035,x+.035]
        ax.scatter(dots,[y]*len(dots),s=31,color=col,zorder=3)
    ax.add_patch(FancyArrowPatch((x,.31),(x,.17),arrowstyle='-|>',mutation_scale=12,color=col,lw=1.2))
    for k in range(3):
        ax.scatter(x+(.045*(k-1)),.12,s=26,color=col)
    ax.text(x,.04,[r'$A_0$',r'$A_1$',r'$A_{-1}$'][j],ha='center',fontsize=11)
ax.text(.5,.94,r'$E_t:\ (x,t,w)\mapsto w$',ha='center',fontsize=12)
ax.text(.5,.235,'one image per nonempty fiber',ha='center',fontsize=9,
        bbox=dict(facecolor='white',edgecolor='none',pad=2))
ax=axes[1]
ax.set_title('(b) Ternary double-fiber rigidity',fontsize=12,pad=10)
for x,col in [(0.23,rust),(0.77,green)]:
    ax.add_patch(FancyBboxPatch((x-.19,.20),.38,.22,boxstyle='round,pad=.018',
                                fc=col+'13',ec=col,lw=1.2))
ax.add_patch(FancyBboxPatch((.31,.70),.38,.20,boxstyle='round,pad=.018',
                            fc=blue+'13',ec=blue,lw=1.2))
ax.text(.5,.85,r'$t=0,\ w=0$',ha='center',fontsize=11,color=blue)
ax.scatter([.40,.60],[.77,.77],s=35,color=blue,zorder=4)
ax.text(.4,.72,r'$0$',ha='center',fontsize=10); ax.text(.6,.72,r'$1$',ha='center',fontsize=10)
for x,col,lab in [(.23,rust,r'$t=1$'),(.77,green,r'$t=-1$')]:
    ax.add_patch(FancyArrowPatch((.5,.69),(x,.45),arrowstyle='-|>',mutation_scale=13,color=col,lw=1.2))
    ax.text(x,.37,lab,ha='center',fontsize=10,color=col)
ax.text(.23,.275,r'$x=1-Q_W(y)$',ha='center',fontsize=11)
ax.text(.77,.275,r'$x=Q_W(z)$',ha='center',fontsize=11)
ax.add_patch(FancyArrowPatch((.23,.18),(.77,.18),arrowstyle='<->',mutation_scale=12,color='#333333',lw=1))
ax.text(.5,.085,r'cross distance $=-1-Q_W(y+z)$',ha='center',fontsize=11)
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.88,wspace=.10)
metadata={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=metadata)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
