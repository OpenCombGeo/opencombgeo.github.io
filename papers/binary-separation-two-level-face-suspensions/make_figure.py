from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib import rcParams
p=Path(__file__).resolve().parent
rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','font.size':11,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(6.55,2.52),gridspec_kw={'width_ratios':[1,1.35]})
c1='#dbe5ed'; c2='#e4ebe1'; c3='#31454b'; c4='#246254'
for ax in (a,b): ax.set_aspect('equal'); ax.axis('off')
def poly(ax,pts,fill,edge=c3,lw=.9):
 ax.add_patch(Polygon(pts,closed=True,facecolor=fill,edgecolor=edge,linewidth=lw,joinstyle='round'))
def dots(ax,pts,z=5):
 ax.scatter(*zip(*pts),s=12,color=c3,zorder=z)
# In the lower triangle x2<=x1; in the upper triangle x1<=x2.
poly(a,[(0,0),(1,0),(1,1)],c1); poly(a,[(0,0),(1,1),(0,1)],c2)
dots(a,[(0,0),(1,0),(1,1),(0,1)]);a.text(.69,.28,r'$w=x_2$',ha='center');a.text(.30,.72,r'$w=x_1$',ha='center')
a.text(1.02,1.02,r'$G$',ha='left',va='bottom',color=c4);a.text(.48,-.11,r'$x_1$',ha='center');a.text(-.1,.48,r'$x_2$',ha='right',va='center');a.text(-.015,-.055,r'$0$',ha='right',va='top')
a.set(xlim=(-.28,1.22),ylim=(-.25,1.26));a.set_title('The base',fontsize=11.5,pad=1)
# Orthographic presentation with the raised vertex's projection behind the two visible roof faces.
O=(0,0);X=(1.03,.22);Y=(-.79,.29);D=(.24,.51);A=(.24,1.52)
b.plot([X[0],D[0],Y[0]],[X[1],D[1],Y[1]],linestyle=(0,(3,2)),lw=.8,c='#a1aaa9',zorder=0)
b.plot([D[0],A[0]],[D[1],A[1]],linestyle=(0,(3,2)),lw=.8,c='#a1aaa9',zorder=0)
poly(b,[O,X,A],c1);poly(b,[O,A,Y],c2);dots(b,[O,X,Y,A])
b.text(A[0]+.09,A[1]+.015,r'$(G,1)$',ha='left',va='center',color=c4)
b.text(0,-.08,r'$(0,0,0)$',ha='center',va='top',fontsize=8.5)
b.set(xlim=(-1.12,1.22),ylim=(-.16,1.74));b.set_title('The suspension',fontsize=11.5,pad=1)
fig.subplots_adjust(left=.01,right=.983,bottom=.07,top=.89,wspace=.04)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'A two-level roof over the square','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,facecolor='white')
