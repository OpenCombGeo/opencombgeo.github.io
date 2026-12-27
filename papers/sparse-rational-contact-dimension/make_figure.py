from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':12,'mathtext.fontset':'stix','pdf.fonttype':42})
here=Path(__file__).resolve().parent
f,a=plt.subplots(figsize=(6,2.7))
p=np.array([.92,0]);u=np.array([0,1.3]);x=p+u
a.fill_between([-1.65,1.65],[-.17,-.17],[.17,.17],color='#e9ecec')
a.plot([-1.5,1.6],[0,0],color='#777',lw=1)
a.plot([p[0],p[0]],[0,1.7],ls='--',color='#aaa',lw=1)
def arrow(A,B,c):
    a.annotate('',B,A,arrowprops=dict(arrowstyle='-|>',lw=1.8,color=c,shrinkA=0,shrinkB=0))
arrow((0,0),p,'#287b86');arrow(p,x,'#be6743');arrow((0,0),x,'#333')
a.plot([.77,.77,.92],[0,.15,.15],color='#777',lw=1)
a.scatter([0,p[0],x[0]],[0,0,x[1]],s=15,color='#333',zorder=4)
a.text(-1.6,-.33,r'Neighbor span $W^\perp$',ha='left')
a.text(.4,-.17,r'$p$',color='#287b86',ha='center')
a.text(1.02,.68,r'$u\in W$',color='#be6743')
a.text(.64,1.39,r'$x=p+u$',color='#222',ha='left')
a.text(-.08,-.14,r'$0$',ha='right',va='top')
a.text(-1.53,1.41,r'$\|p\|^2+\|u\|^2=1$',color='#333',ha='left')
a.set(xlim=(-1.73,2.0),ylim=(-.46,1.79),aspect='equal');a.axis('off')
f.savefig(here/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
f.savefig(here/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.06)
