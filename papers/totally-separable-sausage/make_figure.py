from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':11,'pdf.fonttype':42,'text.color':'#263238','axes.labelcolor':'#263238'})
h=3.7
a=1.35
b=.66
theta=np.linspace(0,2*np.pi,320,endpoint=False)
circle=np.column_stack([np.cos(theta),np.sin(theta)])
f1=np.array([[0.,-a],[0.,a]])
f2=np.array([[h,-b],[h,b]])
def hull(points):
 pts=sorted(set(map(tuple,points)))
 def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
 low=[];up=[]
 for x in pts:
  while len(low)>1 and cross(low[-2],low[-1],x)<=0:low.pop()
  low.append(x)
 for x in reversed(pts):
  while len(up)>1 and cross(up[-2],up[-1],x)<=0:up.pop()
  up.append(x)
 return np.array(low[:-1]+up[:-1])
tube1=hull(np.concatenate([v+circle for v in f1]))
tube2=hull(np.concatenate([v+circle for v in f2]))
body=hull(np.concatenate([tube1,tube2]))
fig,ax=plt.subplots(figsize=(8,4.0))
ax.fill(*body.T,color='#c4e3df',alpha=.8)
for tube,c in [(tube1,'#eee0cc'),(tube2,'#dbe2ef')]:
 ax.fill(*tube.T,color=c,edgecolor='#687b83',lw=1,alpha=.95)
ax.plot(*np.vstack([body,body[0]]).T,color='#276c66',lw=2)
ax.axvline(0,color='#687b83',ls='--',lw=1)
ax.axvline(h,color='#687b83',ls='--',lw=1)
ax.plot(*f1.T,color='#95613e',lw=3)
ax.plot(*f2.T,color='#46678f',lw=3)
s=.63
for x,b0 in [(s,a),(h-s,b)]:
 r=np.sqrt(1-s*s)
 ax.plot([x,x],[-(b0+r),b0+r],lw=3.3,color='#5a7774')
 ax.axvline(x,color='#61706f',ls=':',lw=.65)
ax.text(-.51,0,'$F_1+B$',ha='center',va='center',color='#6a4830')
ax.text(h+.58,0,'$F_2+B$',ha='center',va='center',color='#46678f')
ax.text(h/2,.27,'Extra volume',ha='center',color='#276c66',fontsize=12,weight='bold')
ax.annotate('',(s,-2.62),(0,-2.62),arrowprops={'arrowstyle':'<->','lw':1.2,'color':'#526562'})
ax.annotate('',(h,-2.62),(h-s,-2.62),arrowprops={'arrowstyle':'<->','lw':1.2,'color':'#526562'})
ax.text(s/2,-2.48,'$s$',ha='center')
ax.text(h-s/2,-2.48,'$s$',ha='center')
ax.annotate('',(h,-2.96),(0,-2.96),arrowprops={'arrowstyle':'<->','lw':1.2,'color':'#263238'})
ax.text(h/2,-2.92,'$h$',ha='center',va='bottom')
ax.text(0,2.38,'$x_1=0$',ha='center');ax.text(h,1.77,'$x_1=h$',ha='center')
ax.set_xlim(-1.25,h+1.25);ax.set_ylim(-3.15,2.73);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Paired slab slices','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
