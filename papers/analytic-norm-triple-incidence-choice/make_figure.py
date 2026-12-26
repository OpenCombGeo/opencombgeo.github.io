from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(5.4, 3.1))
t = np.linspace(0, 2*np.pi, 721)
x = np.sign(np.cos(t))*np.sqrt(np.abs(np.cos(t)))
y = np.sign(np.sin(t))*np.sqrt(np.abs(np.sin(t)))
# An oblique linear projection of the actual p=4 circle and axial centers.
def project(x, y, z):
    return x + .24*y, .36*y + z
u, v = project(x, y, np.zeros_like(x))
ax.fill(u, v, color='#dceae6', alpha=.9)
ax.plot(u, v, color='#21695e', lw=2)
ax.plot([0, 0], [-.28, 1.78], ls='--', lw=1.1, color='#7a8b8d')
ax.text(-1.09, -.60, r'$C:\ x^4+y^4=1,\ z=0$', fontsize=10, color='#285c55')
ax.scatter([1], [0], color='#154b43', s=27, zorder=5)
ax.text(1.05, -.10, r'$z\in C$', fontsize=10, ha='left', va='top')
heights=[.56, 1.06, 1.55]
cols=['#a46b2e', '#66568e', '#325c91']
for i,(h,col) in enumerate(zip(heights,cols),1):
    ax.plot([0,1],[h,0],lw=1.35,color=col)
    ax.scatter([0],[h],s=28,color=col,zorder=6)
    ax.text(-.09,h,r'$a_%d$'%i,ha='right',va='center',color=col,fontsize=11)
    ax.text(.20,.80*h+.03,r'$d_%d$'%i,color=col,fontsize=10,ha='left',va='bottom')
ax.text(0,1.81,'axis',fontsize=9,ha='center',color='#58666a')
ax.set_xlim(-1.39,1.55); ax.set_ylim(-.74,1.99); ax.set_aspect('equal')
ax.axis('off')
fig.subplots_adjust(left=.02,right=.98,bottom=.03,top=.96)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=250,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
