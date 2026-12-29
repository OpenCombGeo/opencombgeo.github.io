"""Draw the face insertion and the parallel projection used in the proof."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from fractions import Fraction as F

# The left panel is a plane drawing of an abstract graph. Exact orientation
# tests check that each new vertex lies in the prescribed triangular face.
def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1])


t = (-16, 0)
w = (16, 0)
top = (0, 27)
chain = [(0, 20), (0, 13), (0, 6)]
last = top
for v in chain:
    assert min(cross(t,w,v), cross(w,last,v), cross(last,t,v)) > 0
    last = v

# The right panel projects along vertical lines onto y=0.
u0, v0, u1, v1 = -18, -6, 6, 18
left, right, pj, pi = -13, 13, -3, 3
assert u0 < left < v0 < pj < pi < u1 < right < v1
height = lambda x: F(4,5)*(x-pi)
assert height(left) < height(pj) < 0 < height(right)

ink = '#163650'
teal = '#006f66'
red = '#a13f1f'
violet = '#674399'
grey = '#49687a'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
                     'mathtext.fontset':'stix','pdf.fonttype':42})
fig = plt.figure(figsize=(8.7, 3.28))
a = fig.add_axes([.00,.00,.44,1])
b = fig.add_axes([.45,.00,.55,1])
for ax, title in zip((a,b), ('A   Stacking in one face', 'B   Projection onto the common line')):
    ax.set_aspect('equal')
    ax.axis('off')
    ax.text(.5,.953,title,transform=ax.transAxes,color=ink,weight='bold',
            ha='center',va='center',fontsize=11)
a.set(xlim=(-20,20), ylim=(-4,33))
b.set(xlim=(-24,24), ylim=(-16,21))


def line(ax, x, y, col=ink, lw=1.4, **kwargs):
    ax.plot([x[0],y[0]], [float(x[1]),float(y[1])], color=col, lw=lw,
            solid_capstyle='round', **kwargs)


def label(ax, x, y, s, color=ink, size=14):
    ax.text(x,float(y),s,color=color,ha='center',va='center',fontsize=size,
            zorder=8)


for v in chain:
    for edge in [t,w]:
        line(a,v,edge,grey,1.12)
for v in [t,w]:
    line(a,v,top)
line(a,t,w)
line(a,top,chain[-1],teal,2.0)
for v in [t,w,top]:
    a.add_patch(Circle(v,.52,color=ink,zorder=3))
label(a,-17,-1.65,r'$t$')
label(a,17,-1.65,r'$w_i$')
label(a,3.8,26.8,r'$w_{i+1}$')
for j,(x,y) in enumerate(chain):
    a.add_patch(Circle((x,y),1.86,facecolor='#e1f4ef',edgecolor=teal,lw=1.1,zorder=5))
    label(a,x,y+.10,r'$a_'+str(j+1)+'$',teal,12.5)

line(b,(-20,0),(20,0),grey,.7,ls='--')
line(b,(u0,0),(v1,0),ink,2.5)
line(b,(v0,0),(u1,0),red,4.2)
for x in [u0,v0,u1,v1]:
    line(b,(x,-.55),(x,.55),ink if abs(x)>6 else red,1.2)
label(b,-21.0,0,r'$L$')
label(b,-11.8,2.0,r'$u\setminus v$',ink,13)
label(b,11.8,-1.85,r'$v\setminus u$',ink,13)
label(b,.1,2.25,r'$J$',red,13)
for x in [left,right]:
    line(b,(x,0),(x,height(x)),violet,2.25)
    b.scatter([x,x],[0,float(height(x))],s=22,color=violet,zorder=6)
line(b,(pj,-9.6),(pj,10.2),violet,1.36,ls=(0,(4,2)))
label(b,pj,12.35,r'$\ell_j$',violet)
line(b,(-15,height(-15)),(17,height(17)),teal,2.35)
label(b,18.3,12.2,r'$w_i$',teal)
for x,y,col in [(pj,0,violet),(pi,0,teal),(pj,height(pj),teal)]:
    b.scatter([x],[float(y)],s=31,color=col,edgecolors='white',linewidths=.65,zorder=7)
label(b,pj-1.6,2.0,r'$p_j$',violet,13)
label(b,pi+.9,-2.05,r'$p_i$',teal,13)
label(b,pj-1.7,height(pj)+.95,r'$q$',teal)
for ext in ['png','pdf']:
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=240,facecolor='white',
                metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
