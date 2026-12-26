from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(8.0, 3.2))
dark, teal, gray = '#25394a', '#006f72', '#b8c2c9'
ax.set_axis_off()
# Five leaves, one peeled off at each internal node.
nodes = [(0.8, 3.5), (2.4, 2.8), (4.0, 2.1), (5.6, 1.4)]
leaves = [(0.2, 1.0), (1.8, 0.3), (3.4, -0.4), (5.0, -1.1), (7.2, 0.7)]
path_weights = []
for k, (x, y) in enumerate(nodes):
    total = 5-k
    p, q = 1/total, (total-1)/total
    u, v = math.sqrt(math.log2(1/p)), math.sqrt(math.log2(1/q))
    a, b = 2*u/(u+v), 2*v/(u+v)
    path_weights.append(b)
    for endpoint, frac, w, active in ((leaves[k], p, a, False),
           (nodes[k+1] if k < 3 else leaves[-1], q, b, True)):
        xx, yy = endpoint
        color = teal if active else gray
        ax.plot([x,xx],[y,yy], color=color, lw=2.2 if active else 1.6,
                zorder=1, solid_capstyle='round')
        mx, my = (x+xx)/2, (y+yy)/2
        # Branch fractions, measured as shares of the parent's leaves.
        ax.text(mx+(0.19 if not active else 0),my+(0.27 if active else 0),
                f"{(total-1) if active else 1}/{total}"+"   "
                +f"w={w:.2f}",fontsize=8.3,ha='center',va='center',
                color=dark,bbox={'facecolor':'white','alpha':.98,
                                'edgecolor':'none','pad':1.5})
    ax.scatter([x],[y],s=375,facecolor='white',edgecolor=teal,linewidth=1.6,zorder=3)
    ax.text(x,y,f"$X_{k+1}$",fontsize=10,color=dark,ha='center',va='center',zorder=4)
for k,(x,y) in enumerate(leaves):
    active=k==4
    ax.scatter([x],[y],marker='s',s=110,facecolor=teal if active else '#e5e9ec',
               edgecolor=dark,linewidth=1.0,zorder=3)
    ax.text(x,y-.27,f"{k+1}",fontsize=9,ha='center',va='top',color=dark)
ax.text(7.7,3.8,"Highlighted path",ha='right',va='top',fontsize=11,color=teal,fontweight='bold')
ax.text(7.7,3.25,
        r"$\sum w^2$"+f" = {sum(x*x for x in path_weights):.3f}\n"
        +r"$\log_2 5$"+f" = {math.log2(5):.3f}",
        ha='right',va='top',fontsize=10,color=dark,linespacing=1.4)
ax.set_xlim(-.35,8.0)
ax.set_ylim(-1.6,4.2)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
plt.close(fig)
