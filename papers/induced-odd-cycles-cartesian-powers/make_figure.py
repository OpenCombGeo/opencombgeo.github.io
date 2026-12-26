from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
labels = [
    r'$L_{24}$', r'$B_{234}$', r'$L_{23}$', r'$A_{123}$',
    r'$L_{13}$', r'$B_{135}$', r'$L_{15}$', r'$B_{125}$',
    r'$L_{12}$', r'$B_{124}$', r'$A_{124}$'
]
words = [
    '01020', '01220', '01200', '11200', '10200', '10202',
    '10002', '12002', '12000', '12020', '11020'
]
n = len(words)
# Exact triangle-alphabet check: edges precisely at Hamming distance one.
assert len(set(words)) == n
for i in range(n):
    for j in range(i):
        assert (sum(a != b for a,b in zip(words[i],words[j])) == 1) == ((i-j)%n in (1,n-1))
theta = [math.radians(92) - 2*math.pi*i/n for i in range(n)]
pts = [(math.cos(t),math.sin(t)) for t in theta]
fig, ax = plt.subplots(figsize=(5.4,4.0))
teal = '#17665c'
blue = '#475d72'
gold = '#9b5b28'
for i in range(n):
    j = (i+1)%n
    x,y = pts[i]; u,v = pts[j]
    hi = i == 9
    ax.plot([x,u],[y,v],color=gold if hi else '#617278',
            lw=3.0 if hi else 1.35,zorder=1,solid_capstyle='round')
for i,(x,y) in enumerate(pts):
    lower = labels[i].startswith('$L')
    ax.scatter([x],[y],s=45,facecolor='white' if lower else teal,
               edgecolor=blue if lower else teal,linewidth=1.5,zorder=3)
    ax.text(1.15*x,1.15*y,labels[i],ha='center',va='center',fontsize=11,
            color='#243d43')
# The deliberately omitted shared lower neighbor.
mx,my = -.33,.25
for i in (9,10):
    x,y=pts[i]
    ax.plot([x,mx],[y,my],'--',color='#9aa5a5',lw=1.2,zorder=0)
ax.scatter([mx],[my],s=44,facecolor='white',edgecolor='#929c9c',linewidth=1.3,zorder=2)
ax.text(mx+.07,my,r'$L_{14}$ (omitted)',ha='left',va='center',fontsize=9,color='#777f80')
ax.set_xlim(-1.35,1.35)
ax.set_ylim(-1.32,1.32)
ax.set_aspect('equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.99)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=250,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
