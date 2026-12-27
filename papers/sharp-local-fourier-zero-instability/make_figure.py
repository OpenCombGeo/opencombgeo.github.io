"""Illustrate the exact cubic majorant and a Fejer-smoothed two-level profile."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
fig,axes=plt.subplots(1,2,figsize=(8.6,3.0))
ax=axes[0]
x=np.linspace(-1,1,400); cubic=x**3;line=.75*x+.25
ax.plot(x,cubic,lw=2,color='#236b83',label=r'$u^3$')
ax.plot(x,line,lw=1.6,color='#b14f2d',label=r'$3u/4+1/4$')
ax.fill_between(x,cubic,line,color='#d9a280',alpha=.25)
ax.scatter([-.5,1],[-.125,1],color='#b14f2d',s=24,zorder=4)
ax.annotate(r'$-1/2$',(-.5,-.125),xytext=(-.81,.10),arrowprops={'arrowstyle':'-','color':'#6c777c'},fontsize=9)
ax.annotate(r'$1$',(1,1),xytext=(.75,.76),arrowprops={'arrowstyle':'-','color':'#6c777c'},fontsize=9)
ax.set_xlabel('$u$');ax.set_ylabel('moment integrand');ax.grid(alpha=.18)
ax.legend(frameon=False,loc='upper left',fontsize=8)
ax.set_title('Sharp cubic majorant',fontsize=10)
ax=axes[1]
t=np.linspace(-np.pi,np.pi,900)
target=np.where(np.abs(t)<=np.pi/3,1,-.5)
# Fourier coefficients of target: cosine coefficient (3/pi) sin(k pi/3)/k;
# Fejer multiplier (1-k/(n+1)) preserves range and mean.
n=45; p=np.zeros_like(t)
for k in range(1,n+1):
    p+=(1-k/(n+1))*(3/np.pi)*np.sin(k*np.pi/3)/k*np.cos(k*t)
ax.plot(t,target,ls='--',lw=1.2,color='#9c8270',label='target law')
ax.plot(t,p,color='#04785a',lw=1.8,label='smooth profile')
ax.axhline(0,color='#9b9b9b',lw=.8)
ax.set_xticks([-np.pi,-np.pi/3,0,np.pi/3,np.pi],['$-\\pi$','$-\\pi/3$','$0$','$\\pi/3$','$\\pi$'])
ax.set_ylim(-.62,1.14);ax.set_xlabel('phase');ax.grid(alpha=.18)
ax.legend(frameon=False,loc='upper right',fontsize=8)
ax.set_title('Angular moment profile',fontsize=10)
fig.tight_layout(pad=1)
fig.savefig('figure-1.pdf',bbox_inches='tight')
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight')
