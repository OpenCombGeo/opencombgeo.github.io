from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

out = Path(__file__).resolve().parent
dark = '#263b4a'
teal = '#117d78'
pale = '#a4d5ce'
gray = '#d7e0e4'
fig, (ax, bx) = plt.subplots(1,2,figsize=(8.0,3.35),
                            gridspec_kw={'width_ratios':[1.0,1.08]})
# Central section in d=3: B_1^3 ∩ {x_3=0} and the sampling cube.
a = 2/3
b = 1-a
diamond=[(0,1),(1,0),(0,-1),(-1,0)]
octagon=[(a,b),(b,a),(-b,a),(-a,b),(-a,-b),(-b,-a),(b,-a),(a,-b)]
ax.add_patch(Rectangle((-a,-a),2*a,2*a,facecolor=gray,edgecolor=dark,
                       lw=1.3,linestyle='--',label='Sampling cube section'))
ax.add_patch(Polygon(octagon,closed=True,facecolor=pale,edgecolor=teal,lw=1.7,
                     label='Conditioned support'))
ax.add_patch(Polygon(diamond,closed=True,facecolor='none',edgecolor=dark,lw=1.5,
                     label='Crosspolytope section'))
ax.axhline(0,color='#b5bdc2',lw=.65,zorder=0)
ax.axvline(0,color='#b5bdc2',lw=.65,zorder=0)
ax.set_xlim(-1.1,1.1); ax.set_ylim(-1.1,1.1)
ax.set_xticks([-1,-a,0,a,1],['−1','−2/3','0','2/3','1'],fontsize=8)
ax.set_yticks([-1,-a,0,a,1],['−1','−2/3','0','2/3','1'],fontsize=8)
ax.set_aspect('equal')
ax.set_title('(a) Conditioned product measure',fontsize=10,color=dark,pad=9)
ax.text(0,0,'keep',color='#075d59',ha='center',va='center',fontsize=10,fontweight='bold')
for sp in ax.spines.values(): sp.set_visible(False)

# Density of Z=(1−η) ε+η U, with η=0.18 solely for illustration.
eta = .18
height=1/(4*eta)
for lo in [-1,1-2*eta]:
    bx.add_patch(Rectangle((lo,0),2*eta,height,facecolor=pale,edgecolor=teal,lw=1.7))
bx.axhline(0,color=dark,lw=.8)
bx.set_xlim(-1.17,1.17)
bx.set_ylim(-.03,height*1.35)
bx.set_yticks([0,height],['0',r'$1/(4\eta)$'],fontsize=9)
bx.set_xticks([-1,-1+2*eta,0,1-2*eta,1],
             [r'$-1$',r'$-1+2\eta$',r'$0$',r'$1-2\eta$',r'$1$'],fontsize=8)
for tick in bx.get_xticklabels(): tick.set_rotation(30);tick.set_ha('right')
bx.set_title('(b) Smoothed sign density',fontsize=10,color=dark,pad=9)
bx.text(0,height*.68,r'$Z=(1-\eta)\varepsilon+\eta U$',
        ha='center',va='center',fontsize=10,color=dark)
bx.text(0,height*.48,r'$\varepsilon=\pm1,\quad U\sim\mathrm{Unif}[-1,1]$',
        ha='center',va='center',fontsize=8.5,color=dark)
for sp in ('top','right','bottom'): bx.spines[sp].set_visible(False)
bx.spines['left'].set_color('#aab7bf')
bx.tick_params(length=2,color=dark)
fig.subplots_adjust(left=.08,right=.985,bottom=.15,top=.9,wspace=.38)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
plt.close(fig)
