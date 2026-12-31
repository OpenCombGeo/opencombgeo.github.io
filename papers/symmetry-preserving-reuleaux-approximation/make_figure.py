"""Orthographic projections of two opposite junctions of the shifted mesh."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':12})
fig,axs=plt.subplots(1,2,figsize=(8.8,4.2))
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.88,wspace=.07)
N=6
theta=np.pi/(16*N+4)
a=np.sin(theta)/2
i=np.arange(-4,4)
t=np.sin((2*i+1)*theta)/2
for ax,sign,title in zip(axs,[1,-1],['North pole','South pole']):
    F=sign*a*np.where(i%2==0,1,-1)
    assert np.allclose(t[3:5],[-a,a]) and np.allclose(F[3:5],sign*t[3:5])
    assert np.allclose(np.diff(F)**2,np.sin(theta)**2)
    ax.set_aspect('equal')
    ax.set(xlim=(-8.8,8.8),ylim=(-8.7,8.7));ax.axis('off')
    ax.set_title(title,pad=7,color='#1d384b',fontsize=14)
    for X,Y in [(1,0),(0,1)]:
        ax.annotate('',(8.3*X,8.3*Y),(-8.1*X,-8.1*Y),arrowprops={'arrowstyle':'->','linewidth':1,'color':'#8797a2'})
    ax.text(8.15,.62,'$x$',color='#455a64')
    ax.text(.65,7.85,'$y$',color='#455a64')
    for x,y,col in [(F,t,'#007871'),(t,F,'#bf5628')]:
        for sl in [slice(0,4),slice(4,8)]:
            ax.plot(x[sl]/a,y[sl]/a,'-o',lw=1.8,ms=5,color=col)
    ax.plot(F[3:5]/a,t[3:5]/a,'-o',lw=2.7,ms=7,color='#172f45')
    for x,y in zip(F[3:5]/a,t[3:5]/a):
        label='('+('' if x>0 else '−')+'a, '+('' if y>0 else '−')+'a)'
        ax.text(x*1.7,y*2.35,label,color='#172f45',ha='left' if x>0 else 'right',va='center',fontsize=11)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
