from math import gcd,sqrt
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
S=[0];T=[0];D=[0.]
for k in range(1,32):
    tot=sum(gcd(i,k)==1 for i in range(1,k+1))
    S.append(S[-1]+tot);T.append(T[-1]+k*tot)
    D.append(S[-1]-T[-1]/(k+1))
def data(lam):
    b=next(k for k in range(1,len(D)) if lam*D[k]>=1)
    z=[1.]+[sqrt(max(0,1-lam*D[k])) for k in range(1,b)]+[0.]
    u=[(z[k-1]-z[k])/T[k] for k in range(1,b+1)]
    I=sum(u[k-1]*(1-(z[k-1]**2+z[k-1]*z[k]+z[k]**2)/3) for k in range(1,b+1))
    J=sum(u[k-1]*S[k] for k in range(1,b+1))
    return (lam*J-I)/lam**1.5, 3*I-lam*J, [k*sum(u[k-1:]) for k in range(1,b+1)]
lo,hi=.0404892,.0404893
for i in range(45):
    mid=(lo+hi)/2
    if data(mid)[1]>0:lo=mid
    else:hi=mid
l=(lo+hi)/2; v,g,x=data(l)
x=np.array([x[0]]+x)/x[0]
y=np.arange(16)
yy=np.concatenate([-y[:0:-1],y])
xx=np.concatenate([x[:0:-1],x])
fig,ax=plt.subplots(1,2,figsize=(8.5,3.8),gridspec_kw={'width_ratios':[1,1.4]})
ax[0].fill_betweenx(yy,-xx,xx,color='#dcebe3')
ax[0].plot(xx,yy,'o-',ms=2.2,color='#376e54',lw=1)
ax[0].plot(-xx,yy,'o-',ms=2.2,color='#376e54',lw=1)
ax[0].plot([-xx[-1],xx[-1]],[15,15],c='#376e54',lw=1)
ax[0].plot([-xx[0],xx[0]],[-15,-15],c='#376e54',lw=1)
ax[0].set(xlabel='normalized horizontal coordinate',ylabel='row index',title='Feasible special sequence',xlim=(-1.12,1.12),ylim=(-16,16))
lam=np.linspace(.036,.047,700)
vals=np.array([data(w)[0] for w in lam])
ax[1].plot(lam,(vals-.5)*1e5,c='#295d86',lw=1.6)
ax[1].axvspan(16/417,1/23,alpha=.12,color='#71a17a',label='width 15')
ax[1].axhline(15.3,c='#a6604b',ls='--',lw=.8,label='exterior certified bound')
ax[1].plot([l],[(v-.5)*1e5],'o',c='#9e4e37',ms=4)
ax[1].annotate('global maximum',xy=(l,(v-.5)*1e5),xytext=(.0413,17.5),fontsize=8,arrowprops={'arrowstyle':'-','color':'#6d6d6d'})
ax[1].set(xlabel='dual parameter λ',ylabel='10⁵ (P(λ) − 0.5)',title='Scalar dual objective',ylim=(-.5,18.5))
ax[1].legend(fontsize=7,loc='lower right',frameon=False)
for a in ax:
 a.grid(alpha=.18)
 a.spines['top'].set_visible(False);a.spines['right'].set_visible(False)
fig.tight_layout(pad=1)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
