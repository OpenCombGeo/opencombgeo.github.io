import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig,ax=plt.subplots(figsize=(10.5,3.8))
ax.set(xlim=(0,10.5),ylim=(0,3.8));ax.axis('off')
def box(x,y,w,h,t,color='#e7eef5',edge='#496887',fs=12):
 p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.07,rounding_size=0.09',fc=color,ec=edge,lw=1.2)
 ax.add_patch(p);ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,color='#203942')
ax.text(5.25,3.57,'The four nonzero cyclotomic cosets at length 229',ha='center',fontsize=13,color='#29495d',weight='medium')
box(.5,2.38,1.8,.65,r'$C$')
box(2.65,2.38,1.8,.65,r'$-C$')
box(6.05,2.38,1.8,.65,r'$D$',color='#f4ece0',edge='#97754a')
box(8.2,2.38,1.8,.65,r'$-D$',color='#f4ece0',edge='#97754a')
ax.plot([1.4,1.4,3.55,3.55],[2.25,2.11,2.11,2.25],c='#496887',lw=1.4)
ax.plot([6.95,6.95,9.1,9.1],[2.25,2.11,2.11,2.25],c='#97754a',lw=1.4)
ax.text(2.48,1.85,'one quadratic-residue half',ha='center',fontsize=10,color='#496887')
ax.text(8.03,1.85,'the other half',ha='center',fontsize=10,color='#97754a')
box(.55,.38,4.35,.76,'At least one complete pair:\nfull-weight word exists',color='#e5f2e6',edge='#477d50',fs=11)
box(5.60,.38,4.35,.76,'At most one from each pair:\nno full-weight word',color='#f3f4f4',edge='#6a7c84',fs=11)
fig.tight_layout(pad=.4)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
