"""Reproduce the three schematic patterns in the manuscript."""
from pathlib import Path
from datetime import datetime,timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle,FancyBboxPatch
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,3,figsize=(12.7,3.8))
for ax in axs:
 ax.set_xlim(0,10);ax.set_ylim(0,6);ax.axis('off')
ax=axs[0];ax.set_title('Centered',fontweight='bold',pad=8)
ax.add_patch(Rectangle((.5,.9),9,4.4,facecolor='#f4f6f7',edgecolor='#51606a',lw=1.3))
ax.add_patch(Rectangle((.75,1.15),5.0,3.9,facecolor='#d9e8f4',edgecolor='#42628a',lw=1.4))
ax.add_patch(Rectangle((6.05,1.15),3.2,3.9,facecolor='#e0efe2',edgecolor='#4a7c59',lw=1.4))
ax.add_patch(Rectangle((.75,2.4),5.0,1.3,facecolor='#aac8e1',edgecolor='#42628a',lw=1.2))
ax.text(3.25,4.3,'$W$ (uncovered)',ha='center',weight='bold')
ax.text(3.25,3.05,'$A=W\\cap J_A$',ha='center')
ax.text(7.65,3.45,'$T$',ha='center',weight='bold',fontsize=15)
ax.text(7.65,2.6,r'$\dim T=t$',ha='center')
ax.text(5,.47,'$J_A=A+T$',ha='center',color='#385e42')
ax.text(5,5.55,r'$V_0=W\oplus T$',ha='center',weight='bold')
ax=axs[1];ax.set_title('Spread: $t=2$, $q=2$',fontweight='bold',pad=8)
def mul(x,y):
 z=0
 for i in range(2):
  if y>>i&1:z^=x<<i
 return z^7 if z&4 else z
blocks=[[(x<<2)|mul(m,x) for x in range(1,4)] for m in range(4)]+[[1,2,3]]
assert sorted(v for b in blocks for v in b)==list(range(1,16))
colors=['#44688b','#738951','#ad8651','#9c6c79','#677d88']
for j,(b,c) in enumerate(zip(blocks,colors)):
 y=5.1-.94*j
 ax.add_patch(FancyBboxPatch((.5,y-.35),9,.7,boxstyle='round,pad=.05,rounding_size=.13',facecolor=c+'24',edgecolor=c,lw=1.2))
 ax.text(1.2,y,f'$P_{j+1}$',ha='center',va='center',weight='bold',color=c)
 for x,v in zip([3.4,5.9,8.1],b):
  ax.add_patch(Circle((x,y),.24,facecolor=c,edgecolor='none'))
  ax.text(x+.42,y,format(v,'X'),ha='left',va='center',color='#303030')
ax.text(5,.36,'15 binary points (hex digits)',ha='center',fontsize=10)
ax=axs[2];ax.set_title('Complement design: $t=3$',fontweight='bold',pad=8)
ax.add_patch(Rectangle((.5,.75),9,4.6,facecolor='#f4f6f7',edgecolor='#51606a',lw=1.3))
ax.add_patch(Rectangle((.8,1.1),3.7,3.9,facecolor='#e0efe2',edgecolor='#4a7c59',lw=1.4))
ax.text(2.65,3.2,'$C$',ha='center',weight='bold',fontsize=16)
ax.text(2.65,2.45,r'$\dim C=3$',ha='center')
for j,(y,c) in enumerate(zip([1.5,2.65,3.8],colors)):
 ax.add_patch(FancyBboxPatch((5.15,y),3.8,.85,boxstyle='round,pad=.06,rounding_size=.13',facecolor=c+'24',edgecolor=c,lw=1.2))
 ax.text(7.05,y+.425,f'$Q_{j+1}$' if j<2 else r'$\ldots,Q_{q^6}$',ha='center',va='center',color=c,weight='bold')
ax.text(7.05,5.12,r'$\mathcal{Q}$ (complements)',ha='center',fontsize=9)
ax.text(5,.36,'Every 2-space disjoint from $C$ lies in one $Q$.',ha='center',fontsize=9)
fig.subplots_adjust(left=.01,right=.99,bottom=.07,top=.88,wspace=.10)
meta={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Title':'Three geometric intersection patterns','Author':'OpenCombGeo'}
fig.savefig(root/'figure-1.pdf',metadata=meta);fig.savefig(root/'figure-1.png',dpi=180,metadata={'Title':'Three geometric intersection patterns','Software':'Matplotlib'})
