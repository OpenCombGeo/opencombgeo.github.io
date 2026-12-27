from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':12,'mathtext.fontset':'stix','pdf.fonttype':42})
here=Path(__file__).resolve().parent
f,ax=plt.subplots(1,2,figsize=(7.1,3.2))
for a,m,col,c,label in [(ax[0],3,'#b55e3c','-2/5',r'(a) Triangle in $U_1$'),(ax[1],5,'#287b86','2/5',r'(b) Pentagon in $U_2$')]:
 theta=np.linspace(0,2*np.pi,500)
 a.plot(np.cos(theta),np.sin(theta),lw=1,color='#b5b5b5')
 angles=np.pi/2+np.arange(m)*2*np.pi/m
 p=np.column_stack((np.cos(angles),np.sin(angles)))
 a.fill(p[:,0],p[:,1],color=col,alpha=.12)
 a.plot(np.r_[p[:,0],p[0,0]],np.r_[p[:,1],p[0,1]],color=col,lw=1.5)
 a.plot([0,p[0,0]],[0,p[0,1]],ls='--',lw=1,color='#777')
 a.plot([0,p[1,0]],[0,p[1,1]],ls='--',lw=1,color='#777')
 a.scatter(p[:,0],p[:,1],facecolor=col,edgecolor='white',s=62,zorder=3)
 a.plot(0,0,'o',color='#777',ms=2)
 a.set(aspect='equal',xlim=(-1.18,1.18),ylim=(-1.21,1.18))
 a.axis('off'); a.set_title(label,pad=3)
 val=r'-1/2' if m==3 else r'\cos(2\pi/5)'
 a.text(0,-1.13,rf'$\max_{{x\neq y}}\langle x,y\rangle={val}<{c}$',ha='center',va='center',fontsize=12,color='#252525')
f.text(.5,.015,r'$U_1\perp U_2,\qquad c_1+c_2=0$',ha='center',fontsize=13,color='#252525')
f.subplots_adjust(left=.01,right=.99,top=.9,bottom=.15,wspace=.04)
f.savefig(here/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
f.savefig(here/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.06)
