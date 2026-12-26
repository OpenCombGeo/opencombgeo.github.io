from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#263238','text.color':'#263238','axes.edgecolor':'#a3afad','xtick.color':'#455a64','ytick.color':'#455a64','pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.6,3.8),gridspec_kw={'width_ratios':[1,1.3]})
a=np.deg2rad(40); theta=np.deg2rad(29); ss=.58;t=.95;y=np.array([np.cos(theta),np.sin(theta)])
q=np.linspace(-.10,1.22,90);ax.plot(q,np.zeros_like(q),color='#869692',lw=1)
phi=np.linspace(-a,a,120);ax.plot(np.cos(phi),np.sin(phi),color='#267671',lw=2.8)
lo=np.linspace(-np.pi,np.pi,250);ax.plot(np.cos(lo),np.sin(lo),color='#c7d0cf',ls='--',lw=.8)
ax.annotate('',(1.13,0),(0,0),arrowprops={'arrowstyle':'->','color':'#263238','lw':1.2});ax.annotate('',y,(0,0),arrowprops={'arrowstyle':'->','color':'#02665f','lw':1.9})
ax.annotate('',y,(t,0),arrowprops={'arrowstyle':'->','color':'#c56b31','lw':1.8})
ax.plot([y[0],y[0]],[0,y[1]],ls=':',color='#526a70');ax.plot([0,t,y[0]],[0,0,y[1]],'o',ms=3,color='#263238')
arc=np.linspace(0,theta,60);ax.plot(.28*np.cos(arc),.28*np.sin(arc),color='#02665f',lw=1.2)
ax.text(.3,.07,r'$\theta$',color='#02665f');ax.text(1.06,-.12,r'$o$');ax.text(t-.03,-.12,r'$to$');ax.text(y[0]-.03,y[1]+.09,r'$y$');ax.text(1.0,.22,r'$\sum\alpha_i u_i$',fontsize=9,color='#c56b31')
ax.text(y[0]-.04,.25,r' $\sin\theta$',ha='right',va='center',color='#526a70',fontsize=9);ax.text(.03,.78,r'$\theta\leq \arcsin s$',color='#02665f',fontsize=11)
ax.set_xlim(-.12,1.35);ax.set_ylim(-.45,1.07);ax.set_aspect('equal');ax.axis('off');ax.set_title('Anchored selection',loc='left',fontweight='bold',color='#153e3b')
x=np.linspace(.005,np.pi/2,300)
old=2/(2+1/np.tan(x/2))/x
new=np.sin(x)/x
vol=np.pi*(2-3*np.cos(x)+np.cos(x)**3)/(4*x)
bx.plot(x,new,label=r'$\sin a/a$ (new)',lw=2.7,color='#02665f')
bx.plot(x,old,label=r'$B(a)/a$ (Goel)',lw=1.8,color='#c56b31')
bx.plot(x,vol,label=r'volume bound ($S^4$)',lw=1.7,color='#647c91')
bx.axhline(1,ls=':',color='#454d4e',lw=1.0,label='Angular conjecture')
bx.set(xlim=(0,np.pi/2),ylim=(0,1.07),xlabel='Cap radius $a$',ylabel='Guaranteed ratio')
bx.set_xticks([0,np.pi/8,np.pi/4,3*np.pi/8,np.pi/2],[r'$0$',r'$\pi/8$',r'$\pi/4$',r'$3\pi/8$',r'$\pi/2$'])
bx.set_yticks([0,.25,.5,.75,1]);bx.grid(axis='y',alpha=.15);bx.legend(loc='lower right',frameon=False,prop={'size':9})
bx.set_title('Bounds for the inradius sum',loc='left',fontweight='bold',color='#153e3b')
fig.subplots_adjust(left=.03,right=.99,top=.87,bottom=.15,wspace=.31)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Spherical cap covering bound','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
