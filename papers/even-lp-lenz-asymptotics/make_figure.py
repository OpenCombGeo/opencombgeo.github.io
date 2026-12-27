from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parent
p=4; R=2**(-1/p)
fig,axs=plt.subplots(1,2,figsize=(6.1,2.85))
t=np.linspace(0,2*np.pi,1000)
# Standard parametrization of an lp circle by its polar angle.
def curve(theta):
 c,s=np.cos(theta),np.sin(theta); radius=R/(np.abs(c)**p+np.abs(s)**p)**(1/p)
 return radius*c,radius*s
for ax,(a,b),color in zip(axs,[(1,2),(3,4)],['#326b8d','#1b8a69']):
 x,y=curve(t);ax.plot(x,y,color='#adbac0',lw=1.2)
 arc=np.linspace(.13,.49,120);xx,yy=curve(arc);ax.plot(xx,yy,color=color,lw=3,solid_capstyle='round')
 r=np.linspace(.15,.47,7);xx,yy=curve(r);ax.scatter(xx,yy,s=27,facecolor=color,edgecolor='white',linewidth=.65,zorder=3)
 ax.axhline(0,color='#c4ccd0',lw=.8);ax.axvline(0,color='#c4ccd0',lw=.8)
 ax.set_aspect('equal');ax.set_xlim(-1,1);ax.set_ylim(-1,1)
 ax.set_xticks([-.8,0,.8]);ax.set_yticks([-.8,0,.8]);ax.tick_params(labelsize=8,length=2)
 ax.set_xlabel(rf'$x_{a}$',fontsize=10,labelpad=1);ax.set_ylabel(rf'$x_{b}$',fontsize=10,labelpad=1)
 ax.set_title(rf'Coordinate plane $V_{{{(a+1)//2}}}$',fontsize=11,pad=7)
 ax.spines[['top','right']].set_visible(False)
fig.text(.5,.015,r'$\|x\|_4^4+\|y\|_4^4=\frac{1}{2}+\frac{1}{2}=1\quad(x\in V_1,\ y\in V_2)$',ha='center',fontsize=11,color='#263238')
fig.subplots_adjust(left=.095,right=.985,top=.89,bottom=.20,wspace=.31)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None});fig.savefig(out/'figure-1.png',dpi=180)
