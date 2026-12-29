"""Exact cut-profile enumeration and spectral-simplex illustration for C6."""
from fractions import Fraction as F
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
from matplotlib import rcParams
rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
p=Path(__file__).resolve().parent
P=set()
for bits in range(1,63):
 c=[(bits>>i)&1 for i in range(6)]
 e=[sum(c[i]!=c[j] for i in range(6) for j in range(6) if min((i-j)%6,(j-i)%6)==r) for r in (1,2,3)]
 P.add((F(e[1],e[0]), F(2*e[2],e[0])))
assert P=={(F(0),F(1)),(F(1,2),F(1)),(F(1),F(0)),(F(1),F(1,2)),(F(1),F(1)),(F(2),F(2)),(F(2),F(3))}
def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(P):
 pts=sorted(P); lo=[]; up=[]
 for x in pts:
  while len(lo)>=2 and cross(lo[-2],lo[-1],x)<=0:lo.pop()
  lo.append(x)
 for x in reversed(pts):
  while len(up)>=2 and cross(up[-2],up[-1],x)<=0:up.pop()
  up.append(x)
 return lo[:-1]+up[:-1]
H=hull(P)
assert H==[(F(0),F(1)),(F(1),F(0)),(F(2),F(2)),(F(2),F(3))]
S=[(3,4),(1,0),(0,1)]
fig,ax=plt.subplots(figsize=(6.1,3.8))
ax.add_patch(Polygon(S,closed=True,facecolor='#e7eaf0',edgecolor='#45566a',lw=1.5,zorder=1))
ax.add_patch(Polygon([(float(x),float(y)) for x,y in H],closed=True,facecolor='#b0dbca',edgecolor='#16816b',lw=1.7,zorder=2))
ax.scatter([float(x) for x,y in P],[float(y) for x,y in P],s=27,c='#177863',edgecolor='white',linewidth=.65,zorder=4)
ax.scatter([3],[4],s=55,facecolor='white',edgecolor='#b83b36',lw=1.8,zorder=5)
for (x,y),label,offset in zip(S,[r'$s_1$',r'$s_2$',r'$s_3$'],[(8,-2),(8,7),(8,7)]):ax.annotate(label,(x,y),xytext=offset,textcoords='offset points',color='#374151' if label!=r'$s_1$' else '#a5322d',fontsize=12,weight='medium')
ax.set(xlim=(-.28,3.43),ylim=(-.25,4.53),xlabel=r'$W_2/W_1$',ylabel=r'$W_3/W_1$',xticks=range(4),yticks=range(5))
ax.set_aspect(.70,adjustable='box')
ax.grid(color='#d7dee2',alpha=.6,linewidth=.55,zorder=0)
handles=[Line2D([0],[0],color='#45566a',lw=2,label=r'$K_2$: spectral simplex'),Line2D([0],[0],color='#16816b',lw=2,label=r'$K_1$: cut hull'),Line2D([0],[0],marker='o',ls='',color='#177863',label='cut profiles')]
ax.legend(handles=handles,loc='upper left',frameon=False,fontsize=9)
fig.tight_layout(pad=.5)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo figure script','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure script'})
plt.close(fig)
print('C6 exact cut profiles:',len(P),'hull vertices:',len(H),'spectral vertices:',S)
