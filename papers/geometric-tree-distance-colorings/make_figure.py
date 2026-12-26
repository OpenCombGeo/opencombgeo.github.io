from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11,
    'mathtext.fontset': 'stix', 'pdf.fonttype': 42,
})
blue, orange, green, gray = '#316d98', '#b06329', '#39775b', '#4d6067'
fig, ax = plt.subplots(figsize=(6.1, 4.0))
# Centers vi=(0,0), vj=(4,0). Here m=3, k=2, rho=7/2.
# z=(2,3/2) is in both sectors; x=(1,-5/2), y=(3,-5/2)
# are in the forward/backward sectors respectively, at mutual distance 7.
ax.plot([0,4], [0,0], color=gray, lw=2.1, zorder=1)
ax.scatter(range(5), [0]*5, s=35, c=gray, ec='white', lw=.8, zorder=4)
for xx, yy, color in [(1,-2.5,blue),(2,1.5,green),(3,-2.5,orange)]:
    ax.plot([xx,xx],[0,yy], color=color, lw=2.6, zorder=2)
    sgn = 1 if yy > 0 else -1
    ints = [sgn*z for z in range(1,int(abs(yy))+1)]
    ax.scatter([xx]*len(ints),ints,c=color,s=32,ec='white',lw=.8,zorder=4)
    ax.scatter(xx, yy, s=72, c=color, marker='o',ec='white',lw=.9,zorder=5)
ax.scatter([0,4],[0,0],s=78,c=[blue,orange],ec='white',lw=.9,zorder=5)
ax.text(-.09,.22,r'$v_i$',color=blue,ha='center',va='bottom',fontsize=14)
ax.text(4.09,.22,r'$v_j$',color=orange,ha='center',va='bottom',fontsize=14)
ax.text(2.12,1.54,r'$z$',color=green,ha='left',va='center',fontsize=15)
ax.text(.92,-2.57,r'$x$',color=blue,ha='center',va='top',fontsize=15)
ax.text(3.08,-2.57,r'$y$',color=orange,ha='center',va='top',fontsize=15)
ax.text(2.16,.83,r'$\rho-k=3/2$',ha='left',va='center',color=green,fontsize=11)
ax.text(.83,-1.23,r'$\rho-1=5/2$',ha='right',va='center',color=blue,fontsize=11)
ax.text(3.17,-1.23,r'$\rho-k+1=5/2$',ha='left',va='center',color=orange,fontsize=11)
ax.text(2,-.25,r'$2k=4$',color=gray,ha='center',va='top',fontsize=12)
ax.set(xlim=(-1.08,5.08),ylim=(-3.02,1.98),aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=220,facecolor='white')
plt.close(fig)
