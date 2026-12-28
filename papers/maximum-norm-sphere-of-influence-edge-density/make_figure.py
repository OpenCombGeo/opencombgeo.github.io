from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1.1,1]})
ax=axs[0]
colors=['#557f96','#a2bbc6','#a2bbc6','#b47a54']
bins=[(-2,-1,True,False),(-1,0,True,False),(0,1,True,True),(1,2,False,True)]
for j,(lo,hi,lc,rc) in enumerate(bins):
    y=.67+.16*(j%2)
    ax.plot([lo,hi],[y,y],lw=3.0,color=colors[j],solid_capstyle='butt')
    for x,closed in [(lo,lc),(hi,rc)]:
        ax.scatter([x],[y],s=28,c=colors[j] if closed else 'white',edgecolors=colors[j],linewidths=1.2,zorder=3)
    ax.text((lo+hi)/2,y+.13, ['[−2,−1)','[−1,0)','[0,1]','(1,2]'][j],ha='center',color='#334155',fontsize=8.5)
ax.plot([-2.2,2.2],[.4,.4],color='#64748b',lw=.8)
for x in range(-2,3):
    ax.plot([x,x],[.36,.44],color='#64748b',lw=.8)
    ax.text(x,.27,str(x).replace('-','−'),ha='center',color='#475569')
ax.annotate('',xy=(-1,.07),xytext=(-2,.07),arrowprops={'arrowstyle':'<->','lw':1.2,'color':'#557f96'})
ax.annotate('',xy=(2,.07),xytext=(1,.07),arrowprops={'arrowstyle':'<->','lw':1.2,'color':'#b47a54'})
ax.text(0,-.07,'boundary pairs must use different bins',ha='center',color='#334155',fontsize=9)
ax.set_xlim(-2.2,2.2);ax.set_ylim(-.19,1.05);ax.axis('off');ax.set_title('(a) Four coordinate bins',pad=6)
ax=axs[1]
i=(-1,.15);j=(1.35,-.25);z=(0,0)
for point,r,c,lbl in [(i,1,'#137a87','$i$'),(j,1.35,'#b47a54','$j$')]:
    x,y=point
    ax.add_patch(Rectangle((x-r,y-r),2*r,2*r,facecolor=c,alpha=.12,edgecolor='none'))
    ax.add_patch(Rectangle((x-r,y-r),2*r,2*r,fill=False,edgecolor=c,lw=1.4))
    ax.scatter([x],[y],s=23,c=c,zorder=5)
    ax.text(x-.10,y+.17,lbl,color=c,fontsize=11)
ax.plot([0,0],[max(i[1]-1,j[1]-1.35),min(i[1]+1,j[1]+1.35)],lw=3,color='#475569',alpha=.6,zorder=2)
ax.scatter([0],[0],s=23,c='#263747',zorder=6)
ax.text(-.09,-.29,'$z$',ha='right',color='#263747',fontsize=11)
for a,b,col,lab in [(i[0],0,'#137a87','$r_i$'),(0,j[0],'#b47a54','$r_j$')]:
    ax.annotate('',xy=(b,-1.2),xytext=(a,-1.2),arrowprops={'arrowstyle':'<->','lw':1.0,'color':col})
    ax.text((a+b)/2,-1.47,lab,ha='center',color=col)
ax.set_aspect('equal');ax.set_xlim(-2.2,2.9);ax.set_ylim(-1.73,1.30);ax.axis('off');ax.set_title('(b) Common witness on the boundary',pad=6)
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.88,wspace=.2)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},facecolor='white')
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')
plt.close(fig)
