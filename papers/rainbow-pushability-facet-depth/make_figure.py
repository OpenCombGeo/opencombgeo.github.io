import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7,2.7))
words=['000','001','010','011','100','101','110','111']
for i,w in enumerate(words):
    c='#accac8' if i<4 else '#e4b98e' if i<6 else '#d3d8de'
    ax.add_patch(Rectangle((i,0),1,1,facecolor=c,edgecolor='white',linewidth=2))
    ax.text(i+.5,.5,w,ha='center',va='center',family='monospace',fontsize=12)
for l,h,t in [(0,4,r'$d_1=3$'),(4,6,r'$d_2=2$'),(6,7,r'$d_3=1$'),(7,8,r'$d_4=1$')]:
    ax.plot([l+.05,l+.05,h-.05,h-.05],[1.1,1.3,1.3,1.1],color='#234c52',lw=1.5)
    ax.text((l+h)/2,1.45,t,ha='center',fontsize=11)
ax.set(xlim=(-.05,8.05),ylim=(-.15,1.85))
ax.axis('off')
fig.tight_layout()
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
