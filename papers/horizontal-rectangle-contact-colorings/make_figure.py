"""Two exact horizontal-contact configurations. No external files required."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from itertools import combinations

navy='#253b54';teal='#10776f';rust='#aa4325'
light='#f5f8fc';green='#d7f0ec';peach='#fbe3d3'
fig,(left,right)=plt.subplots(1,2,figsize=(9,3.54))
fig.subplots_adjust(left=.01,bottom=.02,top=.98,right=.99,wspace=.10)
def draw(ax,rects,colors,text):
    ax.set_aspect('equal')
    ax.axis('off')
    for k,(a,b,c,d) in rects.items():
        fill,ink=colors[k]
        ax.add_patch(Rectangle((a,c),b-a,d-c,facecolor=fill,edgecolor=navy,lw=1.15))
        if k in text:
            ax.text((a+b)/2,(c+d)/2,'$'+k+'$',color=ink,ha='center',va='center',fontsize=12)
    edges=set()
    for i,j in combinations(rects,2):
        a,b,c,d=rects[i];e,f,g,h=rects[j]
        x,y=max(a,e),min(b,f)
        u,v=max(c,g),min(d,h)
        if x>y or u>v:continue
        assert u==v and y>x
        edges.add(frozenset((i,j)))
        ax.plot([x,y],[u,u],color=navy,linewidth=2.0,solid_capstyle='butt')
    return edges

A={'S':(0,12,0,1.5),'T':(0,12,8,9.5),'L':(0,1.5,1.5,8),'R':(10.5,12,1.5,8),
   'U_1':(2.5,5.5,1.5,4),'U_2':(6.5,9.5,1.5,4),'X':(3,9,4,6),'V':(4,8,6,8)}
p={k:((green,teal) if k in ['L','R'] else (peach,rust) if k.startswith('U') else (light,navy)) for k in A}
assert len(draw(left,A,p,A))==10
left.set(xlim=(-.13,12.13),ylim=(-.13,9.63))
B={'C':(-10,110,-10,0),'z_1':(0,30,20,50),'z_2':(20,50,10,20),'z_3':(40,70,20,30),'z_4':(60,90,30,50),'z_5':(10,110,50,60)}
for i,x in enumerate((0,30,50,70,90),1):
    B['y_'+str(i)]=(x+2,x+5,0,B['z_'+str(i)][2])
p={k:((green,teal) if k=='C' else (rust,rust) if k.startswith('y') else (light,navy)) for k in B}
G=draw(right,B,p,[k for k in B if not k.startswith('y')])
H=set()
for i in range(1,6):
    y,z='y_'+str(i),'z_'+str(i)
    H.update([frozenset(['C',y]),frozenset([y,z]),frozenset([z,'z_'+str(i%5+1)])])
assert G==H
right.set(xlim=(-12,112),ylim=(-23.8,73.8))
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
