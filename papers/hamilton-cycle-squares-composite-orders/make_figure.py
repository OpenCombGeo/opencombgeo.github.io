"""Reproduce the two local segments before and after the replacement."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Arc

p=Path(__file__).resolve().parent
plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(8,2.38))
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
ax.set_aspect('equal')
ax.axis('off')
ax.set_xlim(-2.2,14.6)
ax.set_ylim(-.72,4.14)
ink,teal,orange,slate='#15324a','#026e65','#a74919','#506777'
def segment(labels,x,y):
    ax.plot([x-.45,x+len(labels)-.55],[y,y],lw=1.2,c=slate,zorder=1)
    for i,a in enumerate(labels):
        color,fill=(orange,'#ffefe3') if a in ['U',r'\infty'] else ((teal,'#e1f4ef') if a.startswith('Z') else (ink,'#ffffff'))
        ax.add_patch(Circle((x+i,y),.368,facecolor=fill,edgecolor=color,lw=1.25,zorder=3))
        ax.text(x+i,y,'$'+a+'$',ha='center',va='center',color=color,fontsize=12 if a.startswith('V') else 14,zorder=4)
def arc(a,b):
    ax.add_patch(Arc(((a+b)/2,0),b-a,1.35 if b-a==1 else 2.48,theta1=0,theta2=180,color=teal,lw=1.4,zorder=2))
for y,name in [(2.77,'Before'),(0,'After')]:
    ax.text(-.72,y,name,va='center',ha='right',weight='bold',color=ink,fontsize=10)
    ax.text(9,y,r'$\cdots$',va='center',ha='center',fontsize=14,color=slate)
    segment(['V_{10}','V_{11}','U' if y else r'\infty','V_{13}','V_{14}'],10,y)
segment(['A','B','C','D'],2.5,2.77)
segment(['A','B','U','Z_0','Z_2','Z_3','Z_1','C','D'],0,0)
for a,b in [(0,2),(3,4),(3,5),(4,5),(4,6),(5,6)]:arc(a,b)
ax.text(4,3.55,'Insertion between B and C',color=slate,fontsize=10,ha='center')
ax.text(12,3.55,'Replacement at position 12',color=slate,fontsize=10,ha='center')
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=230)

