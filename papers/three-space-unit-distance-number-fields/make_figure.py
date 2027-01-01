import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(8,3.15))
ax.set(xlim=(0,8),ylim=(0,3.15));ax.axis('off')
def box(x,y,w,h,t,fc):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.07',edgecolor='#526373',facecolor=fc,lw=1))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=11,color='#1d3043')
box(2.2,2.4,3.6,.53,'Local degrees at primes above 2','#e8eef3')
for x in [1.9,6.1]:
    ax.annotate('',xy=(x,1.66),xytext=(4,2.35),arrowprops=dict(arrowstyle='->',color='#526373',lw=1.2))
box(.2,1.03,3.4,.62,'Some odd degree\nDivision quaternion algebra','#fff0e2')
box(4.4,1.03,3.4,.62,'All degrees even\nSplit at all finite places','#e6f4f1')
for x in [1.9,6.1]:
    ax.annotate('',xy=(x,.51),xytext=(x,.97),arrowprops=dict(arrowstyle='->',color='#526373'))
ax.text(1.9,.26,r'$\chi(K^3)=2$',ha='center',va='center',fontsize=13)
ax.text(6.1,.26,r'$\chi(K^3)=\chi(\mathbb{R}^3)$',ha='center',va='center',fontsize=13)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
