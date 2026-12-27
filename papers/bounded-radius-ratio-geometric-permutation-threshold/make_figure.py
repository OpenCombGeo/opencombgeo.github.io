"""Reproduce the two explanatory panels from the displayed formulas."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
root=Path(__file__).resolve().parent
f,(l,r)=plt.subplots(1,2,figsize=(8,2.52),gridspec_kw={'width_ratios':[1.47,1]})
f.subplots_adjust(left=.025,right=.98,bottom=.22,top=.81,wspace=.22)
R=32
l.set_aspect('equal')
l.add_patch(Circle((0,R),R,facecolor='#dfe6e9',edgecolor='#455860',lw=1.15))
for t,k in [(-2/R,'A'),(2/R,'B')]:
 x,y=(R+1+1/(100*R))*math.sin(t), R-(R+1+1/(100*R))*math.cos(t)
 l.add_patch(Circle((x,y),1,facecolor='#fff5e3',edgecolor='#754b27',lw=1))
 l.text(x,y-.10,k,ha='center',va='center',fontsize=11,color='#543617')
for angle,style in [(-4/R,'--'),(0,'-'),(4/R,'-.')]:
 x0,x1=-5.4,5.4
 l.plot([x0,x1],[x0*math.tan(angle)+R*(1-1/math.cos(angle)),x1*math.tan(angle)+R*(1-1/math.cos(angle))],style,color='#24616c',lw=1.25)
l.text(0,.68,'G',va='center',ha='center',color='#374950',fontsize=11)
l.set_xlim(-5.4,5.4); l.set_ylim(-2.2,1.08); l.axis('off')
l.set_title('Three tangent transversals',loc='left',fontweight='medium',fontsize=10,pad=9)
for j in range(4):
 y=3-j
 r.plot([2*j,2*j+1],[y,y],lw=6,color='#507883',solid_capstyle='butt')
 r.text(-.18,y,r'$\rho='+str(4**j)+'$',ha='right',va='center',fontsize=8)
r.set_xlim(-.12,7.25);r.set_ylim(-.45,3.55)
r.set_yticks([]);r.set_xticks(range(8));r.set_xlabel(r'$\log_2(32t/R)$',fontsize=9,labelpad=1)
r.tick_params(axis='x',length=3,color='#637078',labelsize=8);r.spines[['left','right','top']].set_visible(False)
r.spines['bottom'].set_color('#74858e');r.set_title('One band per size scale',loc='left',fontweight='medium',fontsize=10,pad=8)
f.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Three tangents and separated size bands','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
f.savefig(root/'figure-1.png',dpi=215,bbox_inches='tight',pad_inches=.05)
