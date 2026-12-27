"""Illustrate the exact two-anchor formula; no numerical claim depends on this plot."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a=0.7
beta=np.arccos(a)
theta=0.3
fig,axs=plt.subplots(1,2,figsize=(8.5,3.55),gridspec_kw={'width_ratios':[1,1.18]})
ax=axs[0]
q=np.linspace(beta,2*np.pi-beta,800)
x=np.cos(q); y=np.sin(q)
ax.fill(x,y,color='#e1ece8',edgecolor='#28675d',linewidth=1.5)
r=np.linspace(0,2*np.pi,500)
ax.plot(np.cos(r),np.sin(r),color='#777777',ls='--',lw=.8)
ax.plot([-1,-1],[-1.28,1.25],lw=1.3,color='#2d5891')
ax.text(-1.07,1.18,r'$H_B$',color='#2d5891',ha='right',va='center',fontsize=10)
A=np.array([np.cos(theta),-np.sin(theta)])
b=np.cos(beta-theta)
v=np.linspace(-1.2,1.15,100)
ax.plot((b+np.sin(theta)*v)/np.cos(theta),v,color='#2d5891',lw=1.3)
ax.text((b+np.sin(theta)*(-1.1))/np.cos(theta)-.06,-1.15,r'$H_A$',color='#2d5891',ha='right',fontsize=10)
psi=.34
N=np.array([np.cos(psi),np.sin(psi)])
point=np.array([a,np.sqrt(1-a*a)])
line_y=np.linspace(-1.05,1.22,100)
ax.plot((N@point-N[1]*line_y)/N[0],line_y,color='#ad602f',lw=1.2)
ax.annotate('',xy=point+.34*N,xytext=point,arrowprops=dict(arrowstyle='->',color='#ad602f',lw=1.2))
ax.text(.83,1.05,r'$n(\psi)$',color='#ad602f',fontsize=10)
pa=np.array([a,-np.sqrt(1-a*a)])
ax.annotate('',xy=pa+.34*A,xytext=pa,arrowprops=dict(arrowstyle='->',color='#2d5891',lw=1.2))
ax.text(1.07,-.92,r'$A$',color='#2d5891',fontsize=10)
ax.annotate('',xy=(-1.29,0),xytext=(-1,0),arrowprops=dict(arrowstyle='->',color='#2d5891',lw=1.2))
ax.text(-1.29,.12,r'$B$',color='#2d5891',fontsize=10)
ax.text(-.18,.12,r'$K_a$',fontsize=12,ha='center',color='#28675d')
ax.set_aspect('equal'); ax.set_xlim(-1.43,1.6); ax.set_ylim(-1.28,1.38); ax.axis('off')
ax=axs[1]
ph=np.linspace(-.11,.11,1200)
colors=['#2d5891','#28675d','#ad602f']
for psi,col in zip([.26,.3,.34],colors):
    s=np.sin(psi)/np.sin(theta)
    f=np.cos(beta-psi+ph)+s*(np.cos(beta-theta-ph)-np.cos(beta-theta))
    f-=f.max()
    ax.plot(ph,f,color=col,lw=1.8)
    ax.text(ph[np.argmax(f)],.00022,rf'$\psi={psi:.2f}$',color=col,ha='center',va='bottom',fontsize=8)
    ax.fill_between(ph,-.00015,f,where=f>-.00015,color=col,alpha=.16)
ax.axhline(-.00015,color='#666666',lw=.9,ls='--')
ax.set_xlim(-.11,.11); ax.set_ylim(-.0038,.00062); ax.set_xticks([-.10,-.05,0,.05,.10])
ax.set_xlabel(r'orientation $\phi$')
ax.set_ylabel(r'$F(\phi,\psi)-\max_\phi F(\phi,\psi)$')
ax.grid(alpha=.22); ax.spines[['top','right']].set_visible(False)
fig.tight_layout(pad=.5)
fig.savefig('figure-1.pdf',bbox_inches='tight')
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight')
