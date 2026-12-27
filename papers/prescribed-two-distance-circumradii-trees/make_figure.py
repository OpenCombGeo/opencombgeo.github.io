from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,3.55))
ax.set_aspect('equal')
ax.axis('off')
ax.set_xlim(-3.35,3.35); ax.set_ylim(-2.01,1.48)
dark='#233441'; teal='#166158'; ochre='#985c20'
def link(a,b,color=dark,width=.75):
    ax.plot([a[0],b[0]],[a[1],b[1]],color=color,lw=width,zorder=1,solid_capstyle='round')
def pt(x,c=dark,s=12,open_=False):
    ax.scatter(*x,c=('white' if open_ else c),edgecolors=c,s=s,linewidths=.85,zorder=3)
def fan(x,num,R,aa,bb,color):
    for j in range(num):
        th=math.radians(aa+(bb-aa)*j/(num-1)); z=(x[0]+R*math.cos(th),x[1]+R*math.sin(th))
        link(x,z,color);pt(z,color,13,True)
def name(x,y,t,col=dark,align="center",size=10):
    ax.text(x,y,t,ha=align,va='center',color=col,fontsize=size)
hub=(0,.06); crit=[(-2.05,.08),(2.05,.08)]
for c,aa,bb in [(crit[0],87,273),(crit[1],-93,93)]:
    link(hub,c,width=1.15);fan(c,16,.91,aa,bb,teal);pt(c,teal,30)
    name(c[0],1.22,'16 leaves',teal)
fan(hub,7,.82,48,132,dark);name(0,1.10,'7 leaves')
v=(.17,-.62); center=(.42,-1.23)
link(hub,v,ochre,1.15);link(v,center,ochre,1.15);pt(v,ochre,16,True)
fan(center,5,.59,200,342,ochre);pt(center,ochre,30);pt(hub,dark,42)
name(-.13,-.11,'hub',dark,'right',9)
name(1.37,-1.22,'6-leaf star',ochre,'left')
fig.subplots_adjust(0,0,1,1)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'A tree with squared circumradius two','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},facecolor='white')
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')

