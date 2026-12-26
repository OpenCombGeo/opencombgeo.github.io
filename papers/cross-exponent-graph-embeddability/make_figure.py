from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

p=Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family':'DejaVu Serif', 'font.size':9,
    'mathtext.fontset':'dejavuserif', 'axes.spines.top':False,
    'axes.spines.right':False, 'pdf.fonttype':42,
})
teal='#116d69'
blue='#36688d'
gray='#626e76'
shade='#d8efea'
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'width_ratios':[1,1.45]})

# A schematic of the source four-point metric (displayed with t=0.62).
t=.62
O=np.array([0.,0.]); M=np.array([1.,0.])
A=np.array([1.,t]); B=np.array([1.,-t])
for P,Q in [(O,A),(O,B)]:
    ax.plot([P[0],Q[0]],[P[1],Q[1]],color=blue,lw=1.35)
ax.plot([0,1],[0,0],color=gray,lw=1.25)
ax.plot([1,1],[-t,t],color=teal,lw=1.65)
ax.scatter([0,1,1,1],[0,0,t,-t],c=[gray,teal,teal,teal],s=24,zorder=3)
ax.text(-.06,.02,r'$O$',ha='right',va='center')
ax.text(.93,-.105,r'$M$',ha='right',va='top',color=teal)
ax.text(1.05,t+.015,r'$A_+$',ha='left',va='center')
ax.text(1.05,-t-.035,r'$A_-$',ha='left',va='center')
ax.text(.5,-.075,r'$1$',ha='center',va='top',color=gray)
ax.text(.48,.37,r'$R_q(t)$',ha='center',va='bottom',rotation=32,color=blue)
ax.text(.49,-.375,r'$R_q(t)$',ha='center',va='top',rotation=-32,color=blue)
ax.text(1.07,t/2,r'$t$',ha='left',va='center',color=teal)
ax.text(1.07,-t/2,r'$t$',ha='left',va='center',color=teal)
ax.annotate('',xy=(1.34,t),xytext=(1.34,-t),arrowprops={'arrowstyle':'<->','color':gray,'lw':.8})
ax.text(1.40,0,r'$2t$',ha='left',va='center',color=gray)
ax.set(xlim=(-.28,1.68),ylim=(-.95,.94),aspect='equal')
ax.axis('off')
ax.set_title(r'Four points in $\ell_q^2$',fontsize=9.5,pad=3)

# Exponent ranges. The complement is not classified in this theorem.
x=np.linspace(1.,4.7,500)
bx.fill_between(x,np.maximum(x,2),4.7,color=shade,lw=0)
bx.fill_between(x,1.,np.minimum(x,2),color=shade,lw=0)
bx.plot(x,x,color=gray,ls=(0,(4,3)),lw=1.0)
bx.axhline(2,color=gray,ls=':',lw=.85)
bx.axvline(2,color=gray,ls=':',lw=.85)
bx.text(1.16,4.27,r'$q>\max(p,2)$',color=teal,ha='left',va='center',fontsize=9.4)
bx.text(1.16,3.98,r'$K_4$ excluded',color=teal,ha='left',va='center',fontsize=9)
bx.text(2.17,1.52,r'$q<\min(p,2)$',color=teal,ha='left',va='center',fontsize=9.4)
bx.text(2.17,1.23,r'$K_4$ excluded',color=teal,ha='left',va='center',fontsize=9)
bx.text(3.54,3.68,r'$q=p$',color=gray,rotation=35,fontsize=8.5,ha='center',va='bottom')
bx.set(xlim=(1,4.7),ylim=(1,4.7),xticks=[1,2,3,4],yticks=[1,2,3,4],
       xlabel=r'Target exponent $p$',ylabel=r'Source exponent $q$')
bx.set_title('Exponent regions',fontsize=9.5,pad=3)
bx.tick_params(length=3,pad=2)
fig.subplots_adjust(left=.035,right=.985,bottom=.18,top=.88,wspace=.31)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
plt.close(fig)
