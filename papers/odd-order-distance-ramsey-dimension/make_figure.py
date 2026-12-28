from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42,'axes.unicode_minus':False})
fig,axs=plt.subplots(1,2,figsize=(9,3.8))
blue='#2c5f8a'; red='#b45248'; orange='#a95a18'; green='#36734d'; gray='#626c78'
def box(ax,x,y,w,h,fc,ec,txt,fs=10):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.018,rounding_size=0.025',facecolor=fc,edgecolor=ec,linewidth=1.5))
    ax.text(x+w/2,y+h/2,txt,ha='center',va='center',color=ec,fontsize=fs)
def pt(ax,x,y,color):
    ax.add_patch(Circle((x,y),.035,facecolor=color,edgecolor='white',linewidth=1.0,zorder=3))
for ax in axs: ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
ax=axs[0]
ax.set_title('High-degree core',fontsize=13,color=blue,pad=8,weight='medium')
box(ax,.08,.72,.26,.15,'#f9ecea',red,'$R$\nred high')
box(ax,.38,.72,.24,.15,'#f4f4f4',gray,'$Z$\nbalanced')
box(ax,.66,.72,.26,.15,'#edf4f9',blue,'$B$\nblue high')
ax.plot([.08,.08,.62,.62],[.68,.64,.64,.68],color=red,lw=1.6)
ax.text(.35,.59,r'$C=R\cup Z$',color=red,ha='center')
ax.add_patch(FancyArrowPatch((.35,.54),(.35,.42),arrowstyle='-|>',mutation_scale=12,color=gray,lw=1.1))
box(ax,.08,.28,.84,.12,'#edf4f9',blue,r'Blue matching on $C$',11)
for x0,x1 in [(0.23,0.42),(.58,.77)]:
    ax.plot([x0,x1],[.18,.18],color=blue,lw=2.2);pt(ax,x0,.18,blue);pt(ax,x1,.18,blue)
ax.text(.50,.07,r'Matching deficiency $\longrightarrow$ Tutte barrier',color=gray,ha='center',fontsize=9.5)
ax=axs[1]
ax.set_title('Suitable residual matchings',fontsize=13,color=blue,pad=8,weight='medium')
xs=[.25,.42,.59,.76]
for base,label in [(0.72,'$j=0$'),(.27,r'$j\geq2$')]:
    ya,yb=base+.05,base-.12
    ax.text(.08,ya,'$A$',ha='center',va='center',color=orange)
    ax.text(.08,yb,'$B$',ha='center',va='center',color=green)
    if base>.5:
        for xx in xs:ax.plot([xx,xx],[ya,yb],color=gray,lw=1.8,zorder=2)
    else:
        for yy in (ya,yb):
            for i,j in [(0,1),(2,3)]:ax.plot([xs[i],xs[j]],[yy,yy],color=gray,lw=1.8,zorder=2)
    for xx in xs:pt(ax,xx,ya,orange);pt(ax,xx,yb,green)
    ax.text(.92,(ya+yb)/2,label,color=blue,ha='center',va='center',fontsize=10)
ax.text(.50,.035,r'$A$: non-neighbors of $u$; $B$: neighbors of $u$',color=gray,fontsize=9,ha='center')
fig.subplots_adjust(left=.025,right=.975,bottom=.045,top=.89,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Title':'Matching cores and suitable residual matchings','Author':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Matching cores and suitable residual matchings','Software':'Matplotlib'})
plt.close(fig)
