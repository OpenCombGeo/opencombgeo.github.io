from pathlib import Path
from datetime import datetime,timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42,'axes.unicode_minus':False})
fig,axs=plt.subplots(1,2,figsize=(9,3.8))
blue='#234e73'; orange='#a95a18'; green='#36734d'; gray='#626c78'
def box(ax,x,y,w,h,fc,ec,txt,fs=11):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.024,rounding_size=0.018',facecolor=fc,edgecolor=ec,linewidth=1.6)); ax.text(x+w/2,y+h/2,txt,ha='center',va='center',color=ec,fontsize=fs)
for ax,title,dim,rank,desc in [
 (axs[0],'Ordinary higher intersection',r'$Q=S/T$, rank $a+1$',r'$\dim(P\cap Q)=0$',r'Exception $W$: $\dim(W\cap T)=t-1$'),
 (axs[1],'One forbidden intersection rank',r'$Q=S/T$, rank $k$',r'$\dim(P\cap Q)=t-1$',r'All $q^{kt}$ complements $W$ of $T$ in $S$')]:
 ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off');ax.set_title(title,pad=8,fontsize=13,color=blue,weight='medium')
 box(ax,.13,.69,.74,.15,'#edf4f9',blue,desc,10)
 ax.add_patch(FancyArrowPatch((.5,.69),(.5,.57),arrowstyle='-|>',mutation_scale=12,color=gray,linewidth=1.2))
 ax.text(.53,.626,'quotient by $T$',ha='left',va='center',color=gray,fontsize=9)
 box(ax,.13,.39,.74,.16,'#eff6ef',green,dim,12)
 ax.add_patch(FancyArrowPatch((.5,.39),(.5,.265),arrowstyle='-|>',mutation_scale=12,color=gray,linewidth=1.2))
 box(ax,.13,.075,.74,.17,'#fdf2e8',orange,'Excluded star members:\n'+rank,11)
 ax.text(.5,.016,r'$P=K/T$ has rank $a=k-t$',ha='center',va='center',color=gray,fontsize=9)
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.89,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Title':'Two balanced Grassmannian extremal constructions','Author':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Two balanced Grassmannian extremal constructions','Software':'Matplotlib'})
plt.close(fig)
