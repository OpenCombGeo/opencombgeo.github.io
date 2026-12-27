from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.collections import LineCollection
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,(a,b)=plt.subplots(1,2,figsize=(8.5,2.50),gridspec_kw={'width_ratios':[1.45,1]})
ink='#263b44';teal='#006565';orange='#ad6734';gray='#849194'
a.axis('off');a.set_xlim(-4.3,4.4);a.set_ylim(-.35,1.58);a.set_title('One sorted coordinate',fontsize=11)
rows=[(-3.65,[-1.85,-.75,.05,1.15],3.7)]
for yy in [1.01,.15]:a.plot([-3.8,3.83],[yy,yy],color=gray,lw=.9)
vals=[-3.65,-1.85,-.75,.05,1.15,3.7]
for x in vals:a.scatter(x,1.01,s=36,edgecolor=ink,facecolor=teal if x in vals[1:-1] else orange,zorder=3)
for x in vals[1:-1]: a.scatter(x,.15,36,edgecolor=ink,facecolor=teal,zorder=3)
for x in [vals[1],vals[-2]]:
 a.scatter(x,.15,100,edgecolor=orange,facecolor='none',lw=1.5,zorder=4)
for x,y in [(vals[0],vals[1]),(vals[-1],vals[-2])]:
 a.annotate('',xy=(y,.23),xytext=(x,.92),arrowprops={'arrowstyle':'->','color':orange,'lw':1.3,'shrinkB':4})
a.text(-3.75,1.25,'before',fontsize=8,color=ink);a.text(-3.75,-.10,'after',fontsize=8,color=ink)
a.text(0,-.17,'rings mark tied extremes',ha='center',fontsize=8,color=ink)
b.set_aspect('equal');b.set_xlim(-.055,.79);b.set_ylim(-.045,.76);b.axis('off');b.set_title('Simplex contact',fontsize=11)
a1=[(.03,.07),(.65,.07),(.03,.69)];a2=[(.31,.41),(.41,.41),(.31,.51)]
for verts,col in [(a1,teal),(a2,orange)]:b.add_patch(Polygon(verts,closed=True,facecolor=col+'23',edgecolor=col,lw=1.8))
b.annotate('common point',xy=(.31,.41),xytext=(.48,.57),fontsize=8,ha='center',color=ink,arrowprops={'arrowstyle':'->','color':ink,'lw':.8,'shrinkB':4})
b.scatter(.31,.41,s=20,color=ink,zorder=3)
fig.tight_layout(pad=.45)
for ext in ['pdf','png']:fig.savefig(p/('figure-1.'+ext),dpi=210,facecolor='white')
