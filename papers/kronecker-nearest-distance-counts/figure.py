from pathlib import Path
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
d=2; delta=1/(100*d); M=2**d; Q=2*M
w=np.array([2**(d-j) for j in range(1,d+1)])
b=np.array([-1-delta*(d-i+1) for i in range(1,d+1)])
A=np.diag([2+delta*(d-i) for i in range(1,d+1)])
for i in range(d):
    for j in range(i+1,d): A[i,j]=delta*w[j]/(10*M)
bits=np.array(list(itertools.product([0,1],repeat=d)))
x=b[None,:]+bits@A.T
q=M+1+bits@w
r=(np.max(np.abs(x),axis=1)-1)/delta
fig,(ax,ay)=plt.subplots(1,2,figsize=(6.3,2.65),gridspec_kw={'width_ratios':[1,1.12]})
ax.plot([x[0,0],x[1,0],x[3,0],x[2,0],x[0,0]],
        [x[0,1],x[1,1],x[3,1],x[2,1],x[0,1]],ls='--',lw=1,color='#9daab0')
ax.axhline(0,color='#d1d9db',lw=0.8);ax.axvline(0,color='#d1d9db',lw=0.8)
colors=['#2a6675','#478b99','#b67645','#a24b3e']
for i,(xx,yy) in enumerate(x):
    ax.scatter(xx,yy,s=26,color=colors[i],zorder=3)
    dx=.12 if xx<0 else -.12;dy=.13 if yy<0 else -.13
    ax.text(xx+dx,yy+dy,''.join(str(a) for a in bits[i]),ha='left' if xx<0 else 'right',va='bottom' if yy<0 else 'top',fontsize=10,color=colors[i])
ax.set(xlim=(-1.27,1.27),ylim=(-1.27,1.27),xlabel='Spatial coordinate 1',ylabel='Spatial coordinate 2',xticks=[-1,0,1],yticks=[-1,0,1]);ax.set_aspect('equal')
for a in [ax,ay]:
    a.spines['top'].set_visible(False);a.spines['right'].set_visible(False);a.tick_params(labelsize=8);a.xaxis.label.set_size(9);a.yaxis.label.set_size(9)
ay.plot(q,r,color='#82959b',lw=1)
for i in range(4): ay.scatter(q[i],r[i],s=35,color=colors[i],zorder=3)
ay.set_xticks(q);ay.set_ylim(-1.25,2.35);ay.set_xlabel('Record time index');ay.set_ylabel(r'$(\|x\|_\infty-1)/\delta$')
ay.annotate('strict drop',xy=(q[1],r[1]),xytext=(q[1]+.28,r[1]+.2),fontsize=8,color='#52666e',arrowprops={'arrowstyle':'->','color':'#52666e','lw':.7})
fig.tight_layout(pad=.5)
fig.savefig(p/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.1,facecolor='white')
