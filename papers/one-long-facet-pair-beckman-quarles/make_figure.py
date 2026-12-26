from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

out = Path(__file__).resolve().parent
h = math.sqrt(3)/2
P = {'x': (0,0), 'u': (1,0), '2u': (2,0),
     'v': (.5,h), 'u+v': (1.5,h)}
triangles = [
    ('x','u','v'),
    ('u','v','u+v'),
    ('u','2u','u+v')
]
for tr in triangles:
    for j in range(3):
        a,b = P[tr[j]],P[tr[(j+1)%3]]
        assert abs(math.dist(a,b)-1)<1e-10
fig, ax = plt.subplots(figsize=(6.2,2.9))
for k,tr in enumerate(triangles):
    fill = ['#d3e8e2','#f1f3f2','#d3e8e2'][k]
    ax.add_patch(Polygon([P[v] for v in tr],closed=True,
                         facecolor=fill,edgecolor='none',zorder=0))
good = '#597579'
teal = '#17665c'
edges = {tuple(sorted((tr[j],tr[(j+1)%3]))) for tr in triangles for j in range(3)}
crossed = {tuple(sorted(e)):i+1 for i,e in enumerate([('u','v'),('u','u+v')])}
bad = {tuple(sorted(e)) for e in [('x','u'),('u','2u'),('v','u+v')]}
for e in sorted(edges):
    p,q = [P[v] for v in e]
    ax.plot([p[0],q[0]],[p[1],q[1]],
            color=teal if e in bad else good,
            lw=3.0 if e in bad else 1.8 if e in crossed else 1.25,
            ls='--' if e in crossed else '-',
            zorder=2 if e in bad else 1)
for e,i in crossed.items():
    p,q=[P[v] for v in e]
    xx=(p[0]+q[0])/2
    yy=(p[1]+q[1])/2
    ax.text(xx,yy+.045, str(i), ha='center',va='center',
            fontsize=12,color='#334d53',
            bbox={'boxstyle':'circle,pad=.22','fc':'white','ec':'#597579','lw':1.0},zorder=4)
labels={'x':r'$x$', 'u':r'$x+u$', '2u':r'$x+2u$',
        'v':r'$x+v$', 'u+v':r'$x+u+v$'}
for name,(xx,yy) in P.items():
    ax.scatter([xx],[yy],s=46,facecolor='white',edgecolor='#1c5b54',
               lw=1.5,zorder=5)
    ax.text(xx,yy+(.13 if yy>0 else -.13),labels[name],
            ha='center',va='bottom' if yy>0 else 'top',
            fontsize=12,color='#203b41')
ax.annotate('',xy=(1.68,-.46),xytext=(.32,-.46),
            arrowprops={'arrowstyle':'->','lw':1.4,'color':'#17665c'})
ax.text(1,-.53,r'translation by $u$',ha='center',va='top',
        fontsize=11,color='#17665c')
ax.set_xlim(-.23,2.23)
ax.set_ylim(-.68,1.20)
ax.set_aspect('equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.99)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=250,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
