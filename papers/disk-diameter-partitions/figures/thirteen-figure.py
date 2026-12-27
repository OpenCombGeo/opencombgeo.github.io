from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
t=.11215311886291995
A=2*np.arcsin(np.sqrt(t));L=np.pi-3*A
P=1.5*t+1j*(-.5+4.5*t-4*t*t)
w=-2*np.angle(P)
a=L-A
x=.7*a+.3*w;y=.3*a+.7*w
W=[x,A,A,A,A,A,y,L-y,A,L-x]
names=['$x$','$A$','$A$','$A$','$A$','$A$','$y$','$L-y$','$A$','$L-x$']
ang=np.r_[-x,-x+np.cumsum(W)]
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.5,3.8),gridspec_kw={'width_ratios':[1.43,1]})
fig.subplots_adjust(left=.03,right=.96,bottom=.12,top=.89,wspace=.27)
for i,n in enumerate(names):
  u=np.linspace(ang[i],ang[i+1],80);c=('#bc5a39' if i in (0,9) else '#7a6296' if i in (6,7) else '#36676e')
  ax.plot(np.cos(u)*.5,np.sin(u)*.5,c=c,lw=2.2)
  ax.scatter([.5*np.cos(u[0])],[.5*np.sin(u[0])],s=9,color='#234750',zorder=3)
  mid=(u[0]+u[-1])/2
  ax.text(.606*np.cos(mid),.606*np.sin(mid),n,ha='center',va='center',size=10,color=c)
z=np.exp(5j*A)*np.conj(P)
for v,n,dx,dy in [(P,'$P$',.035,.001),(z,'$P_6$',-.01,-.048)]:
 ax.plot([0,v.real],[0,v.imag],c='#aab7b7',ls='--',lw=1)
 ax.scatter([v.real],[v.imag],s=27,color='#1f5256',zorder=3)
 ax.text(v.real+dx,v.imag+dy,n,size=10,color='#1f5256')
ax.set(aspect='equal',xlim=(-.71,.71),ylim=(-.69,.67));ax.axis('off')
ax.set_title('A. Boundary arcs and forced points',loc='left',size=11,color='#204b51')
bx.add_patch(Rectangle((a,a),w-a,w-a,facecolor='#e0eeeb',edgecolor='#386e70',lw=1.4))
bx.scatter([x],[y],s=25,color='#bc5a39')
pad=.03
bx.set(aspect='equal',xlim=(a-pad,w+pad),ylim=(a-pad,w+pad),xticks=[a,w],yticks=[a,w])
bx.set_xticklabels(['$L-A$','$w$']);bx.set_yticklabels(['$L-A$','$w$'])
bx.set_xlabel('$x$');bx.set_ylabel('$y$',rotation=0,labelpad=9)
bx.spines[['top','right']].set_visible(False)
bx.tick_params(length=0)
bx.set_title('B. All admissible pairs',loc='left',size=11,color='#204b51')
for ext in ('pdf','svg'):fig.savefig(Path(__file__).with_name('disk13-rigidity.'+ext),bbox_inches='tight',pad_inches=.05)
