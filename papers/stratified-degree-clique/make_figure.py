from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
# One illustrative positive periodic transverse density, not an optimized example.
period=.88; amp=.65; k=2*np.pi/period
F=lambda y:y+amp/k*np.sin(k*y)
g=lambda y:1+amp*np.cos(k*y)
Y=lambda z:brentq(lambda y:F(y)-z,z-amp/k-1e-10,z+amp/k+1e-10)
z=.18*period
D=lambda q:Y(z+q)-Y(z-q)
Q=brentq(lambda q:D(q)-1,.00001,2)
theta=np.linspace(0,np.pi/2,1200)
q=Q*np.sin(theta)
yp=np.array([Y(z+x) for x in q]); ym=np.array([Y(z-x) for x in q])
diff=yp-ym
# Endpoint singularity removed by q=Q sin(theta).
factor=np.zeros_like(q)
factor[:-1]=-2*diff[:-1]/np.sqrt(np.maximum(1e-30,1-diff[:-1]**2))*Q*np.cos(theta[:-1])
facend=-2*Q/np.sqrt(Q*(1/g(yp[-1])+1/g(ym[-1])))
factor[-1]=facend
wp=1+cumulative_trapezoid(factor/g(yp),theta,initial=0)
wm=1+cumulative_trapezoid(factor/g(ym),theta,initial=0)
yy=np.r_[ym[::-1],yp[1:]]
ww=np.r_[wm[::-1],wp[1:]]
j=np.argmin(abs(q-.57*Q))
fig,axs=plt.subplots(1,2,figsize=(8.0,3.55),gridspec_kw={'width_ratios':[1.18,1]})
ax=axs[0]
x=np.linspace(ym[-1],yp[-1],600)
ax.fill_betweenx(x,0,g(x),alpha=.11,color='#226e83')
ax.plot(g(x),x,lw=1.6,color='#226e83')
ax.axhline(Y(z),ls=':',lw=1,color='#888')
for Y0 in [ym[j],yp[j]]:
 ax.axhline(Y0,ls='--',color='#bf6c24',lw=1)
ax.text(1.0,yp[j]+.025,r'$Y(z+q)$',fontsize=11,color='#9c521b')
ax.text(1.0,ym[j]-.045,r'$Y(z-q)$',fontsize=11,color='#9c521b')
ax.text(.07,Y(z)+.017,r'$Y(z)$',fontsize=10,color='#555')
ax.set_xlabel('Transverse density $g(y)$');ax.set_ylabel('Height $y$')
ax.set_title('Paired quantiles',fontsize=11);ax.set_xlim(0,1.9)
ax=axs[1]
ax.fill_betweenx(yy,-np.maximum(ww,0)/2,np.maximum(ww,0)/2,where=ww>0,color='#dcefed')
mask=ww>0
ax.plot(ww[mask]/2,yy[mask],color='#226e83',lw=1.7);ax.plot(-ww[mask]/2,yy[mask],color='#226e83',lw=1.7)
inds=np.where(mask)[0]
for i in [inds[0],inds[-1]]:
 ax.plot([-ww[i]/2,ww[i]/2],[yy[i],yy[i]],color='#226e83',lw=1.7)
if wp[j]>0 and wm[j]>0:
 p1=(-wm[j]/2,ym[j]);p2=(wp[j]/2,yp[j])
 ax.plot([p1[0],p2[0]],[p1[1],p2[1]],color='#bf6c24',lw=1.6,ls='--')
 ax.scatter([p1[0],p2[0]],[p1[1],p2[1]],color='#bf6c24',s=17,zorder=3)
 ax.text(.02,(yp[j]+ym[j])/2+.05,'1',fontsize=11,color='#9c521b')
ax.set_title('Centered sections',fontsize=11);ax.set_xlabel('Tangential coordinate')
ax.set_aspect('equal');ax.set_xlim(-.66,.66)
ax.set_ylim(min(yy)-.055,max(yy)+.055)
axs[0].set_ylim(ax.get_ylim())
ax.set_yticklabels([])
for ax in axs:
 for s in ['right','top']:ax.spines[s].set_visible(False)
fig.tight_layout(pad=1.0,w_pad=1.5)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

