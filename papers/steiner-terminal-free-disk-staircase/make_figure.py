"""Generate the two explanatory diagrams. No numerical certificate is needed."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.titlesize':11,'pdf.fonttype':42,'ps.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.5,3.55),gridspec_kw={'width_ratios':[1,1]})
ax=axs[0]; n=10; t=0.976; th=2*np.pi*np.arange(n)/n+np.pi/2
p=np.stack((np.cos(th),np.sin(th)),axis=1)
ax.add_patch(Circle((0,0),1,fill=False,color='#777777',lw=1))
ax.add_patch(Circle((0,0),t,fill=False,color='#777777',lw=1.1,ls='--'))
for i in range(n-1):
    a,b=p[i],p[i+1]; v=b-a
    ax.plot([a[0],b[0]],[a[1],b[1]],color='#244b75',lw=1.9,zorder=3)
    # Exact circle-line roots (illustrative only)
    A=float(v@v); B=float(2*a@v); C=float(a@a-t*t); D=B*B-4*A*C
    roots=[(-B-np.sqrt(D))/(2*A),(-B+np.sqrt(D))/(2*A)]
    x=np.array([a+r*v for r in roots])
    ax.scatter(x[:,0],x[:,1],s=13,color='#b24c36',zorder=4)
ax.scatter(p[:,0],p[:,1],s=18,color='#244b75',zorder=5)
ax.plot([0,0],[0,t],color='#777777',lw=.8,ls=':')
ax.text(.075,.52,r'$t$',color='#555555')
ax.text(-.09,-.115,r'$o$',fontsize=10,color='#555555')
ax.annotate('deleted side',xy=(.32,.93),xytext=(.18,1.22),ha='center',fontsize=9,
            arrowprops={'arrowstyle':'-','color':'#555555','lw':.7})
ax.set_aspect('equal');ax.set_xlim(-1.28,1.28);ax.set_ylim(-1.18,1.36);ax.axis('off')
ax=axs[1];phi=.42;X=np.sin(phi);Y=np.cos(phi);d=1-Y
x=np.array([0.,1.]);z=np.array([X,Y]);q=np.array([d/np.sqrt(3),Y]);u=np.array([.5,np.sqrt(3)/2])
pprime=q+u*(X+d/np.sqrt(3));a=q-u*.44
theta=np.linspace(.80,2.1,300);ax.plot(np.cos(theta),np.sin(theta),color='#777777',lw=1.3)
ax.plot([a[0],q[0]],[a[1],q[1]],color='#244b75',lw=2.2,zorder=3)
ax.plot([q[0],pprime[0]],[q[1],pprime[1]],color='#777777',lw=1.2,ls='--',zorder=2)
ax.plot([q[0],x[0]],[q[1],x[1]],color='#244b75',lw=2.2,zorder=3)
ax.plot([q[0],z[0]],[q[1],z[1]],color='#244b75',lw=2.2,zorder=3)
ax.plot([x[0],pprime[0],z[0],x[0]],[x[1],pprime[1],z[1],x[1]],color='#b24c36',ls=':',lw=1)
ax.scatter([x[0],z[0],q[0],pprime[0]],[x[1],z[1],q[1],pprime[1]],color=['#244b75','#244b75','#244b75','#b24c36'],s=20,zorder=5)
for p,lab,offset in [(x,'$x$',(-.09,.025)),(z,'$z$',(.03,.01)),(q,'$q$',(-.08,-.075)),(pprime,"$p'$",(.015,.025))]:
    ax.text(p[0]+offset[0],p[1]+offset[1],lab,fontsize=11)
ax.annotate(r'$u$',xy=q+u*.16,xytext=q+u*.23+np.array([.12,-.07]),color='#555555',fontsize=10,
            arrowprops={'arrowstyle':'->','color':'#555555','lw':.8})
ax.set_xlim(-.48,.63);ax.set_ylim(.47,1.43);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.03,right=.99,top=.98,bottom=.03,wspace=.10)
fig.savefig(P/'figure-1.pdf',metadata={'Title':'Steiner disk intersection and twig insertion','Creator':'Matplotlib'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Title':'Steiner disk intersection and twig insertion'})
