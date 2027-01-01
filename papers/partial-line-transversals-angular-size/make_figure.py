"""Reproduce the two local endpoint diagrams, with schematic angular units."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
navy='#163453'; teal='#00796b'; copper='#ad4a17'; light='#e9eef4'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.0))
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.10)
for ax in axs:
    ax.set(xlim=(0,10),ylim=(0,6)); ax.axis('off')
def line(a,x,y,X,Y,col=navy,lw=1,ls='-'):
    a.plot([x,X],[y,Y],c=col,lw=lw,ls=ls,solid_capstyle='round')
def label(a,x,y,t,c=navy,**kw):
    a.text(x,y,t,color=c,ha='center',va='center',**kw)
def bar(a,x,y,X,col):
    line(a,x,y,X,y,col,3)
    a.plot([x,X],[y,y],ls='',marker='o',ms=5,c=col)
a,b=axs
label(a,5,5.55,'(a)   Before and after collapse',fontsize=10)
a.add_patch(Rectangle((4.1,2.9),1.8,2,facecolor=light))
bar(a,.9,4.35,4.5,teal); bar(a,5.5,3.35,9.1,copper)
label(a,.43,4.35,r'$B_i$',teal); label(a,9.57,3.35,r'$B_j$',copper)
for x in [4.1,5.9]: line(a,x,2.9,5,2.1,navy,.8)
line(a,5,.3,5,2.1,navy,.9,'--')
label(a,5.97,2.15,r'$t$')
bar(a,.9,1.56,5,teal); bar(a,5,.56,9.1,copper)
label(a,.43,1.56,r'$I_i$',teal); label(a,9.57,.56,r'$I_j$',copper)
label(b,5,5.55,'(b)   Restoring the overlap',fontsize=10)
for x,s in [(1.2,'h_0'),(4.25,'H_t'),(8.65,'h_1')]:
    line(b,x,1,x,4.78,navy,.8,'--')
    label(b,x,.50,'$'+s+'$')
line(b,1.2,2.45,8.65,4.44,teal,2.2);line(b,1.2,1.92,8.65,1.51,copper,2.2)
line(b,4.25,1.752,4.25,3.265,navy,3)
for col,y in [(teal,3.265),(copper,1.752)]: b.plot(4.25,y,'o',c=col,ms=5)
label(b,9.28,4.44,r'$E_i$',teal);label(b,9.28,1.51,r'$S_j$',copper)
label(b,6.43,2.52,'overlap',fontsize=9)
b.annotate('',xy=(4.34,2.52),xytext=(5.32,2.52),arrowprops=dict(arrowstyle='->',color=navy))
for ext in ('pdf','png'):
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=300,metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
