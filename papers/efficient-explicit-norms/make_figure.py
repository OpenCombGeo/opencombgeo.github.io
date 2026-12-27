import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','font.size':10,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8,2.1),gridspec_kw={'width_ratios':[1,1.35]})
for a in (ax,bx):
    a.axis('off')
# An illustrative algebraic exceptional locus, ray, and interval avoiding it.
x=np.linspace(-.75,1.2,400)
ax.plot(x,.52*x*x-.48*x,color='#64748b',lw=2)
ax.plot(x,-.45*(x-.35)**2+.68,color='#64748b',lw=1.6)
ax.plot([0,1.12],[0,1.12*.38],color='#0f766e',lw=2)
ax.scatter([0],[0],s=29,c='#334155',zorder=4)
ax.scatter([.63],[.63*.38],s=26,c='#0f766e',zorder=4)
ax.annotate(r'$tP$',(.76,.30),(.84,.05),arrowprops={'arrowstyle':'->','color':'#0f766e'},color='#0f766e')
ax.text(-.68,.64,'exceptional coefficients',fontsize=8,color='#475569')
ax.text(-.14,-.17,r'$0$',fontsize=10)
ax.text(.15,.16,'safe short ray',color='#0f766e',fontsize=9,rotation=16)
ax.set_xlim(-.86,1.27);ax.set_ylim(-.35,.86)
# Time line with completed and future stages. No numerical experiment implied.
bx.set_xlim(0,10);bx.set_ylim(-.43,1.47)
bx.annotate('',(9.8,.24),(.2,.24),arrowprops={'arrowstyle':'->','lw':1.4,'color':'#475569'})
for left,right,col in [(0.55,2,'#0f766e'),(2.15,4.0,'#0f766e'),(4.15,7.15,'#94a3b8'),(7.3,9.3,'#94a3b8')]:
    bx.plot([left,right],[.52,.52],lw=9,solid_capstyle='butt',color=col,alpha=.72)
for t,label,c in [(2,r'$t_1$','#0f766e'),(4,r'$t_2$','#0f766e'),(7.15,r'$t_3$','#64748b'),(9.3,r'$t_4$','#64748b')]:
    bx.scatter([t],[.24],s=28,c=c,zorder=4)
    bx.text(t,.02,label,ha='center',color=c)
bx.axvline(5.4,ymin=.12,ymax=.83,color='#c2410c',ls='--',lw=1.4)
bx.text(5.4,1.15,r'cutoff $T$',ha='center',color='#9a3412')
bx.text(2.2,.87,'complete records',ha='center',color='#0f766e',fontsize=9)
bx.text(7.7,.87,'unfinished / future',ha='center',color='#475569',fontsize=9)
bx.text(7.6,-.26,r'tail $\leq 2^{-T}$',ha='center',fontsize=10)
fig.subplots_adjust(left=.025,right=.98,bottom=.07,top=.96,wspace=.15)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
