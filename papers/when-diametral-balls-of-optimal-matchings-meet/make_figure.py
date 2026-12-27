from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.25),gridspec_kw={'width_ratios':[1.35,1]})
dark='#263637'; teal='#126967'; pale='#e6f4f1'; gray='#7b8584'
def text(a,x,y,s,ha='center',va='center',size=9,color=dark):
    a.text(x,y,s,ha=ha,va=va,fontsize=size,color=color)
for xy,uv in [((0,-.4),(2,1.18)),((0,0),(-2,0)),((0,.4),(2,-1.18))]:
    ax.plot([xy[0],uv[0]],[xy[1],uv[1]],color=teal,lw=1.65,zorder=2)
    ax.plot(*xy,'o',mec=dark,mfc='white',ms=4.8,zorder=4)
    ax.plot(*uv,'o',mec=dark,mfc=dark,ms=4.5,zorder=4)
text(ax,-.08,.51,r'$a_+$','right');text(ax,.12,.00,r'$a_0$','left');text(ax,-.08,-.51,r'$a_-$','right')
text(ax,-2.05,.23,r'$b_0$');text(ax,2.10,1.20,r'$b_+$','left');text(ax,2.10,-1.18,r'$b_-$','left')
ax.set_xlim(-2.50,2.57);ax.set_ylim(-1.45,1.50);ax.axis('off');ax.set_title('(a) Opposite heights',fontsize=10,color=dark)
bx.add_patch(Polygon([(-1,0),(0,1),(0,-1)],closed=True,facecolor=pale,edgecolor=teal,lw=1.5))
bx.plot([0,0],[-1.28,1.28],color=dark,lw=1)
bx.plot([-1.2,.18],[-.2,1.18],color=teal,lw=.9)
bx.plot([-1.2,.18],[.2,-1.18],color=teal,lw=.9)
for x,y in [(-1,0),(0,-1),(0,0),(0,1)]: bx.plot(x,y,'o',mec=dark,mfc='white',ms=3.8,zorder=4)
text(bx,-1.05,0,r'$(-1,0)$','right',size=8);text(bx,.09,.98,r'$(0,1)$','left',size=8);text(bx,.09,-.98,r'$(0,-1)$','left',size=8)
text(bx,-.4,.03,'possible\noverlap',size=8,color=teal)
bx.set_xlim(-1.60,.53);bx.set_ylim(-1.40,1.45);bx.set_aspect('auto');bx.axis('off');bx.set_title('(b) The three supporting lines',fontsize=10,color=dark)
fig.subplots_adjust(left=.01,right=.99,top=.85,bottom=.07,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')

