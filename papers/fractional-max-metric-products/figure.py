
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, FancyArrowPatch
plt.rcParams.update({'font.size':13,'font.family':'DejaVu Sans','mathtext.fontset':'stix'})
fig, ax=plt.subplots(figsize=(8,3.8))
fig.patch.set_facecolor('white')
ax.set_xlim(-.4,8.1); ax.set_ylim(-.35,4); ax.axis('off')
# Factor geometry displayed in two fibers; the same projected patch is highlighted.
for j, label in [(2.65,r'$y$'),(1.05,r"$y'$")]:
    ax.plot([.55,4.7],[j,j],color='#c7d4da',lw=1.5)
    ax.text(.05,j,label,ha='center',va='center',fontsize=16)
    ax.add_patch(FancyBboxPatch((1.55,j-.41),2.65,.82,boxstyle='round,pad=0.1,rounding_size=.17',fc='#e4f3ef',ec='#32766c',lw=1.6,alpha=.95))
    x=2.1 if j>2 else 3.65
    for p in (1,1.9,2.1,2.8,3.65,4.5):
        if p!=x: ax.scatter(p,j,s=44,color='#a3b8c2',zorder=3)
    ax.scatter(x,j,s=88,color='#004646',zorder=5)
    ax.text(x,j+.55,r'$(x,y)$' if j>2 else r"$(x',y')$",ha='center',fontsize=14,color='#003f3d')
    ax.text(4.35,j-.39,r'$S_b$',fontsize=14,color='#32766c')
ax.text(2.85,3.78,'The same patch in two fibers',ha='center',va='center',fontsize=13,weight='medium')
for sy in (2.65,1.05):
    ax.add_patch(FancyArrowPatch((4.8,sy),(6.0,1.85),arrowstyle='->',mutation_scale=14,color='#32766c',lw=1.3,connectionstyle='arc3,rad=0'))
ax.add_patch(FancyBboxPatch((6.05,1.25),1.75,1.22,boxstyle='round,pad=.12,rounding_size=.12',fc='#eaf0f6',ec='#496982',lw=1.3))
ax.text(6.925,2.05,r'$F_b$',fontsize=17,ha='center')
ax.text(6.925,1.65,r"$y,\ y'$",fontsize=15,ha='center')
ax.text(6.925,.58,r"$d_Y(y,y')\ne 1$",fontsize=15,color='#26465c',ha='center')
ax.text(2.87,.04,r"$d_X(x,x')\leq 1$",fontsize=16,ha='center',color='#004646')
fig.subplots_adjust(left=.025,right=.975,bottom=.03,top=.98)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
