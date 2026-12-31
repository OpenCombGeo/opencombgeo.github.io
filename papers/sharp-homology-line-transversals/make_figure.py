"""A common translation orbit and a normal slice to the excluded time tuples."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.95))
fig.subplots_adjust(left=.01,right=.99,top=.85,bottom=.03,wspace=.10)
blue='#24638c'; red='#b6472f'; dark='#222222'
for ax,title in ((a,'Ordered times'),(b,'Normal slice for five cubes')):
    ax.set(aspect='equal',xlim=(-1.5,1.5),ylim=(-1.1,1.1))
    ax.axis('off')
    ax.set_title(title,size=12,color=dark,pad=5)
a.plot([-1.38,1.38],[0,0],lw=1.6,color=red)
a.plot([-.54,.54],[0,0],lw=3.0,color=blue)
a.plot([-.54,.54],[0,0],'o',ms=6.5,color=red,zorder=3)
for sign in (-1,1):
    a.annotate('',xy=(1.44*sign,0),xytext=(1.23*sign,0),arrowprops=dict(arrowstyle='->',lw=1.6,color=red))
    a.text(.99*sign,.20,'excluded',ha='center',fontsize=9,color=red)
a.text(0,-.30,'feasible',ha='center',fontsize=10,color=blue)
a.text(0,.66,r'$x\mapsto x+\lambda\mathbf{1}$',ha='center',fontsize=13,color=dark)
a.text(0,-.81,r'$\lambda=\log(1+\alpha)$',ha='center',fontsize=11,color=dark)
b.add_patch(Circle((0,0),1.01,facecolor='#eaf3f7',edgecolor='#7794a7',linestyle='--',linewidth=1.0))
b.add_patch(Circle((0,0),.69,facecolor='none',edgecolor=blue,linewidth=2.2))
b.plot([0],[0],'o',ms=6.5,color=red)
b.text(0,-.26,'excluded',ha='center',fontsize=9,color=red)
b.text(.39,.30,r'$S^1$',ha='center',fontsize=12,color=blue)
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
