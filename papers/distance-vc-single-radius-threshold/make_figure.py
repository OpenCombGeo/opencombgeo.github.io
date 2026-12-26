from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({
 'font.family':'DejaVu Serif','font.size':10,
 'mathtext.fontset':'dejavuserif','pdf.fonttype':42,
})
teal='#116d69'; blue='#36688d'; orange='#a95627'; grey='#626e76'
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[1.25,1]})
centers=[(math.cos(math.pi/2+2*math.pi*j/5),math.sin(math.pi/2+2*math.pi*j/5)) for j in range(5)]
# E={ (x,y,-2y) : x,y in F_5 }; Q(x,y,-2y)=x^2.
# Draw all 25 points and all 125 edges of the t=1 graph.
fibers=[[(cx+.125*math.cos(2*math.pi*k/5),cy+.125*math.sin(2*math.pi*k/5)) for k in range(5)] for cx,cy in centers]
for j in range(5):
 for x,y in fibers[j]:
  for u,v in fibers[(j+1)%5]:
   ax.plot([x,u],[y,v],color=grey,alpha=.16,lw=.55,zorder=1)
for j,pts in enumerate(fibers):
 c=orange if j==0 else teal
 ax.scatter([x for x,y in pts],[y for x,y in pts],s=24,c=c,edgecolor='white',linewidth=.55,zorder=3)
 cx,cy=centers[j]
 label_radius=1.48 if j in (1,4) else 1.28
 ax.text(label_radius*cx,label_radius*cy,rf'$x={j}$',ha='center',va='center',color=c,fontsize=9)
ax.text(0,-1.34,r'$E$: five fibers of size $5$',ha='center',color=grey)
ax.set(xlim=(-1.73,1.73),ylim=(-1.51,1.48),aspect='equal');ax.axis('off')
# Quotient W=F_5; projected adjacency cycle modulo 5.
for j,(x,y) in enumerate(centers):
 u,v=centers[(j+1)%5]
 bx.plot([x,u],[y,v],color=blue,lw=1.6,zorder=1)
for j,(x,y) in enumerate(centers):
 c=orange if j==0 else teal
 bx.scatter([x],[y],s=48,c=c,edgecolor='white',linewidth=.65,zorder=3)
 bx.text(1.18*x,1.18*y,rf'$ {j} $',ha='center',va='center',fontsize=10,color=c)
bx.text(0,-1.34,r'$W = E/R \cong \mathbb{F}_5$',ha='center',color=grey)
bx.set(xlim=(-1.5,1.5),ylim=(-1.51,1.48),aspect='equal');bx.axis('off')
fig.text(.54,.51,r'$\longrightarrow$',ha='center',va='center',color=grey,fontsize=18)
fig.text(.54,.58,r'$\pi$',ha='center',va='center',color=grey,fontsize=11)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.27)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
