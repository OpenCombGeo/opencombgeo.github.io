import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(8,3.0))
ax.set(xlim=(0,12),ylim=(0,4));ax.axis('off')
ax.text(3,3.65,'Front blocks',ha='center',weight='bold')
ax.text(7.5,3.65,'Walsh characters',ha='center',weight='bold')
ax.text(10.5,3.65,'Final weights',ha='center',weight='bold')
for y,h,clr in [(2.25,1,'#c9e6d9'),(1.05,2,'#dfe5f1')]:
 ax.text(.05,y+.38,f'Half {h}',ha='left',va='center',weight='bold')
 for x,w,label in [(1.2,3.6,'equal row power'),(5.2,4.0,'common weight'),(9.6,1.8,rf'$\beta_{h}$')]:
    ax.add_patch(Rectangle((x,y),w,.75,facecolor=clr,edgecolor='#324c50',linewidth=1.1))
    ax.text(x+w/2,y+.375,label,ha='center',va='center')
ax.annotate('deformation',xy=(1.55,2.25),xytext=(1.55,.25),ha='center',arrowprops=dict(arrowstyle='->',color='#475c63'))
ax.text(10.5,.4,r'$\beta_1\ne\beta_2$',ha='center',color='#364c64')
fig.subplots_adjust(left=.02,right=.98,bottom=.045,top=.96)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
