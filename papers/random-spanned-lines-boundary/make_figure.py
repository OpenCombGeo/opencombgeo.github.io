from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11,
    'mathtext.fontset': 'stix', 'pdf.fonttype': 42,
})
blue, orange, green, gray = '#316d98', '#b06329', '#39775b', '#4d6067'
# A simple convex polygon, z and its nearest boundary point p.
verts = np.array([[-2.,0.],[2.3,0.],[2.65,1.3],[1.6,2.4],[-1.6,2.4],[-2.6,.9]])
z = np.array([.0,.85])
p = np.array([.0,.0])
u = np.array([np.cos(.28),np.sin(.28)])
# Intersect the directed line z+t u with all polygon edges.
ts = []
for a,b in zip(verts, np.roll(verts,-1,axis=0)):
    try:
        t,s = np.linalg.solve(np.column_stack((u,a-b)), a-z)
    except np.linalg.LinAlgError:
        continue
    if -1e-10 <= s <= 1+1e-10:
        ts.append(t)
left, right = z+min(ts)*u, z+max(ts)*u
fig, ax = plt.subplots(figsize=(6.1,3.55))
ax.add_patch(Polygon(verts,closed=True,facecolor='#e5edf0',edgecolor=gray,lw=1.6))
ax.add_patch(Circle(z,.85,facecolor='#eff8f5',edgecolor=green,lw=1.4,linestyle='--',zorder=2))
ax.plot([-2.85,2.85],[0,0],color=gray,lw=.8,ls=':',zorder=1)
ax.plot([left[0],z[0]],[left[1],z[1]],color=blue,lw=2.3,zorder=3)
ax.plot([z[0],right[0]],[z[1],right[1]],color=orange,lw=2.3,zorder=3)
ax.scatter([left[0],right[0]],[left[1],right[1]],c=[blue,orange],s=42,zorder=4)
ax.plot([z[0],p[0]],[z[1],p[1]],ls='--',color=green,lw=1.7,zorder=4)
ax.scatter([z[0],p[0]],[z[1],p[1]],c=[gray,green],s=48,ec='white',lw=.8,zorder=5)
ax.text(-.13,1.02,r'$z$',color=gray,ha='right',va='center',fontsize=14)
ax.text(.0,-.17,r'$p$',color=green,ha='center',va='top',fontsize=14)
ax.text(.11,.38,r'$\delta$',color=green,ha='left',va='center',fontsize=14)
ax.text(-1.35,.67,r'$s=r_z(-u)$',color=blue,ha='center',va='bottom',fontsize=13)
ax.text(1.37,1.31,r'$r=r_z(u)$',color=orange,ha='center',va='bottom',fontsize=13)
ax.text(2.40,2.03,r'$K$',color=gray,ha='center',va='center',fontsize=14)
ax.set(xlim=(-2.95,2.95),ylim=(-.31,2.55),aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=220,facecolor='white')
plt.close(fig)
