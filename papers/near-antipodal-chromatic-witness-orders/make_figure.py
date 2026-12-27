"""Illustrate the exact-angle layered construction numerically at q=11.
The drawn positions are for exposition only; the proof uses the intermediate
value argument and not these approximate coordinates.
"""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import brentq
q=11; beta=math.pi/q; b=math.cos(beta); L=math.ceil(math.pi/(2*beta))+1
P=Path(__file__).resolve().parent

def layers(t):
    th=[math.asin(math.sqrt(max(0,(b-t)/(1+b))))]
    for _ in range(L):
        x=th[-1]
        f=lambda y:b*math.cos(x)*math.cos(y)+math.sin(x)*math.sin(y)-t
        th.append(brentq(f,x,x+math.pi,xtol=1e-14))
    return np.array(th)
t=brentq(lambda x:layers(x)[-1]-math.pi/2,math.cos(2*beta),b-1e-10,xtol=1e-14)
th=layers(t); gamma=math.acos(t)
assert beta<gamma<2*beta and abs(th[-1]-math.pi/2)<1e-9
angles=np.arange(q)*(math.pi-beta)
U=np.stack([np.cos(angles),np.sin(angles)],axis=1)
X=np.array([np.column_stack([np.cos(th[j])*U,np.full(q,(-1)**j*np.sin(th[j]))]) for j in range(L)])
A=np.array([0,0,(-1)**L])
for i in range(q):
  assert abs(X[0,i]@X[0,(i+1)%q]+t)<1e-9
  for j in range(L-1):
    assert abs(X[j,i]@X[j+1,(i+1)%q]+t)<1e-9
    assert abs(X[j,(i+1)%q]@X[j+1,i]+t)<1e-9
  assert abs(X[-1,i]@A+t)<1e-9
fig=plt.figure(figsize=(8,3.8))
ax=fig.add_subplot(121,projection='3d')
phi=np.linspace(0,2*np.pi,100); v=np.linspace(0,np.pi,13); u=np.linspace(0,2*np.pi,25)
U0,V0=np.meshgrid(u,v); ax.plot_wireframe(np.sin(V0)*np.cos(U0),np.sin(V0)*np.sin(U0),np.cos(V0),color='#d4d8dd',lw=.35,alpha=.52,rstride=2,cstride=2)
color=['#3478aa','#d78a42']
for j in range(L):
    z=(-1)**j*np.sin(th[j]); rr=np.cos(th[j]); ax.plot(rr*np.cos(phi),rr*np.sin(phi),np.full(len(phi),z),color=color[j%2],lw=.7,alpha=.65)
    ax.scatter(*X[j].T,s=11,color=color[j%2],depthshade=False,alpha=.75)
for i in range(q):
    a,c=X[0,i],X[0,(i+1)%q]
    ax.plot(*np.stack([a,c]).T,color='#6082a0',lw=.6,alpha=.55)
path=np.vstack([X[j,j%q] for j in range(L)]+[A]);ax.plot(*path.T,color='#155f60',lw=2.2);ax.scatter(*path.T,color='#155f60',s=17,depthshade=False);ax.scatter(*A,s=36,color='#a13a3c',depthshade=False)
ax.set(xlim=(-1,1),ylim=(-1,1),zlim=(-1,1));ax.set_box_aspect((1,1,1));ax.view_init(elev=15,azim=-46);ax.set_axis_off();ax.set_title('(a) Alternating latitude realization',fontsize=10)
ax2=fig.add_subplot(122); x=np.cos(th); y=(-1)**np.arange(L+1)*np.sin(th); v=np.linspace(-np.pi/2,np.pi/2,400);ax2.plot(np.cos(v),np.sin(v),color='#b4bcc4',lw=1.1);ax2.axvline(0,color='#b4bcc4',lw=.7);ax2.axhline(0,color='#b4bcc4',lw=.7,ls=':')
for j in range(L):
    ax2.plot([0,x[j]],[0,y[j]],color=color[j%2],lw=.6,alpha=.6);ax2.scatter(x[j],y[j],s=22,color=color[j%2]);ax2.text(x[j]+.04,y[j],str(j),fontsize=8,va='center')
ax2.scatter(x[-1],y[-1],s=36,color='#a13a3c');ax2.text(.07,y[-1]+.05,'apex',fontsize=8,color='#a13a3c');ax2.set_xlim(-.09,1.3);ax2.set_ylim(-1.12,1.12);ax2.set_aspect('equal');ax2.set_axis_off();ax2.set_title('(b) Layer positions in a meridian',fontsize=10)
fig.text(.53,.04,f'q = {q},  L = {L},  angular deficit ≈ {gamma:.3f} radians',ha='center',fontsize=9,color='#334155')
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.11,wspace=.02)
fig.savefig(P/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None});fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
print(q,L,gamma, 'illustrative realization verified to 1e-9')
