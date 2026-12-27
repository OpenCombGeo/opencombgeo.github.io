"""Generate the figure included in the PDF and the web reader."""
from pathlib import Path
from itertools import combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
D=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1.15,1]})
ink='#202c32'; teal='#176164'; wash='#daeae7'; gray='#87999c'
for a in (ax,bx):
 a.set_aspect('equal');a.axis('off')
V={'A':(-1.12,-.78),'B':(.04,-.21),'C':(1.34,-.78),'D':(-.10,1.10),'a':(.25,-.60),'b':(-.49,.08)}
ax.add_patch(Polygon([V[i] for i in 'ABb'],fc=wash,ec='none'))
for i,j in list(combinations('ABCD',2))+[(i,'a')for i in 'ABC']+[(i,'b')for i in 'ABD']:
 x,y=V[i];z,w=V[j];color=teal if i in 'ABb' and j in 'ABb' else ink
 ax.plot([x,z],[y,w],color=color,lw=1.05)
offset={'A':(-12,-7),'B':(5,2),'C':(4,-8),'D':(-3,6),'a':(3,-9),'b':(-10,1)}
for k,(x,y) in V.items():
 ax.scatter(x,y,s=12 if k not in 'ab' else 17,c=teal if k in 'ab' else ink,zorder=3)
 ax.annotate('$'+k+'$',(x,y),offset[k],textcoords='offset points',color=teal if k in 'ab' else ink)
ax.set(xlim=(-1.42,1.62),ylim=(-1.03,1.40));ax.set_title('The two stacked vertices',fontsize=10)
W=[(-.88,-.54),(.98,-.40),(.76,.83),(-.62,.65)];o=(.04,.02)
bx.add_patch(Polygon([W[0],W[1],o],fc=wash,ec='none'));bx.add_patch(Polygon(W,fill=False,ec=ink,lw=1.2))
for v in W:bx.plot([o[0],v[0]],[o[1],v[1]],color=gray,lw=.82)
bx.plot([W[0][0],W[1][0]],[W[0][1],W[1][1]],color=teal,lw=2);bx.scatter(*o,s=16,c=ink,zorder=3)
bx.annotate('$y^0$',o,(2,5),textcoords='offset points');bx.text(.04,-.72,'$y_i=0$',ha='center',color=teal)
bx.set(xlim=(-1.15,1.2),ylim=(-.95,1.1));bx.set_title('Pyramids in a cone section',fontsize=10)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.02,wspace=.17)
for ext in ('pdf','png'):fig.savefig(D/('figure-1.'+ext),dpi=220,bbox_inches='tight',pad_inches=.05)
