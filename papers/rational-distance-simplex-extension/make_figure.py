from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
teal='#087d74'
gray='#72908a'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7))
angles=np.linspace(0,2*np.pi,400)
ax=axs[0]
ax.plot(2*np.cos(angles),np.sin(angles),color=gray,lw=1.35)
s=-1/8
t=-2*s/(.25+s*s)
lam=1+s*t
xs=np.array([-.65,2.1])
ax.plot(xs,1+s*xs,color=teal,lw=1.2)
ax.scatter([0,t],[1,lam],s=39,color=teal,zorder=4)
ax.annotate(r'$(0,1)$',(0,1),xytext=(-29,8),textcoords='offset points',fontsize=10)
ax.annotate(r'$(t,\lambda)$',(t,lam),xytext=(8,-17),textcoords='offset points',fontsize=10)
ax.axhline(0,color='#bdc9c6',lw=.8);ax.axvline(0,color='#bdc9c6',lw=.8)
ax.set(xlim=(-2.2,2.2),ylim=(-1.14,1.30),xlabel=r'$t$',ylabel=r'$\lambda$',title='(a) Rational secant of the conic')
ax.set_aspect('equal')
ax.set_xticks([-2,-1,0,1,2]);ax.set_yticks([-1,0,1])
ax=axs[1]
ax.plot(1+np.cos(angles),np.sin(angles),color=gray,lw=1.35)
for ss in [-1/8,-1/16,-1/32,-1/64]:
 tt=-2*ss/(.25+ss*ss);ll=1+ss*tt
 ax.scatter([tt*tt/2],[tt*ll],s=29,color=teal,zorder=4)
x=t*t/2;y=t*lam
ax.annotate(r'$y$',(x,y),xytext=(7,-4),textcoords='offset points',fontsize=11,color=teal)
ax.plot([0,x],[0,y],color=teal,lw=1.2)
ax.plot([1,x],[0,y],color=gray,lw=1,ls='--')
ax.scatter([0,1],[0,0],s=27,color='#33433f',zorder=4)
ax.annotate(r'$0$',(0,0),xytext=(-10,-16),textcoords='offset points',fontsize=10)
ax.annotate(r'$p_1$',(1,0),xytext=(6,-16),textcoords='offset points',fontsize=10)
ax.annotate('',xy=(0,1.03),xytext=(0,.06),arrowprops={'arrowstyle':'->','color':'#536a66','lw':1.2},fontsize=11,color='#536a66')
ax.text(-.09,.85,r'$v$',color='#536a66',fontsize=10)
ax.axhline(0,color='#bdc9c6',lw=.8)
ax.set(xlim=(-.2,2.15),ylim=(-1.11,1.16),title='(b) Extension near the origin')
ax.set_aspect('equal')
ax.set_xticks([]);ax.set_yticks([])
for ax in axs:
 for spine in ax.spines.values():spine.set_visible(False)
 ax.tick_params(length=0,labelsize=9)
 ax.title.set_fontsize(11)
fig.subplots_adjust(left=.07,right=.98,top=.89,bottom=.18,wspace=.16)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
