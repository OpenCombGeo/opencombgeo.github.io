import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.0,2.95))
ax=axs[0]
V=np.array([[-2.,0.],[-.5,-1.1],[2.,0.],[.5,1.1]])
ax.add_patch(Polygon(V,closed=True,facecolor='#e4e6e9',edgecolor='#68737b',lw=1.1))
for w,col in [(.5,'#4d987a'),(-.5,'#7796bf')]:
 ax.add_patch(Polygon([[-2,0],[2,0],[w,1.1]],closed=True,facecolor=col,edgecolor=col,alpha=.27,lw=1.5))
ax.plot([-2.2,2.2],[0,0],color='#4e4e4e',ls='--',lw=1.0);ax.scatter([-2,2],[0,0],color='#253d4a',s=18,zorder=4)
ax.text(-2,-.12,r'$-x$',ha='center',va='top');ax.text(2,-.12,r'$x$',ha='center',va='top')
ax.text(0,.29,'folded image',fontsize=9,ha='center',color='#244e42')
ax.text(0,-.55,'original body',ha='center',color='#60656b',fontsize=9)
ax.annotate('',xy=(-.5,1.1),xytext=(-.5,-1.1),arrowprops={'arrowstyle':'->','color':'#647b9f','lw':1.2,'connectionstyle':'arc3,rad=-.14'})
ax.set_aspect('equal');ax.set_xlim(-2.3,2.3);ax.set_ylim(-1.35,1.35);ax.axis('off')
ax=axs[1]
a=2;u=1.;v=.17
g=lambda z:np.sqrt(1-z*z/a**2)
x=np.array([u,g(u)]);y=np.array([-v,g(v)])
w=np.linalg.solve(np.vstack([x,y]),[-1,.70])
h=.055
z=x+h*w
theta=np.linspace(0,2*np.pi,400)
ax.fill(a*np.cos(theta),np.sin(theta),color='#e2ece9',alpha=.8)
ax.plot(a*np.cos(theta),np.sin(theta),color='#335f58',lw=1.25)
ax.axhline(0,color='#9c9c9c',ls=':',lw=.8);ax.axvline(0,color='#9c9c9c',ls=':',lw=.8)
for pt,lab in [(x,'x'),(y,'y'),(-x,'-x'),(-y,'-y')]:
 ax.scatter(*pt,color='#273d53',s=18,zorder=4)
 ax.text(pt[0]+(.08 if pt[0]>0 else -.09),pt[1]+(.08 if pt[1]>0 else -.08),'$'+lab+'$',ha='left' if pt[0]>0 else 'right',va='center',fontsize=10)
for sign in [1,-1]:
 ax.annotate('',xy=sign*(x+.17*w),xytext=sign*x,arrowprops={'arrowstyle':'->','color':'#a54b37','lw':1.4})
 ax.scatter(*(sign*z),s=13,color='#a54b37',zorder=4)
ax.text(.3,1.28,'outward direction',ha='center',color='#a54b37',fontsize=8)
ax.set_aspect('equal');ax.set_xlim(-2.28,2.28);ax.set_ylim(-1.45,1.45);ax.axis('off')
fig.tight_layout(pad=.4,w_pad=.8)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight');fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
