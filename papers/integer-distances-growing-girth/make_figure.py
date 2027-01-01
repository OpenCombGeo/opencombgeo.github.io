"""Rational circles before inversion and the resulting lattice path."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.7))
ink,green,red='#213754','#006e71','#ac421b'
for a in (ax,bx):
    a.axis('off');a.set_aspect('equal')
for x,y,r,label,col in [(0,0,3,'A',ink),(1,0,2,'B',green),(0,1,2,'C',red),(4,2,0,'O',ink)]:
    if r: ax.add_patch(plt.Circle((x,y),r,fill=False,color=col,lw=1.35))
    ax.scatter(x,y,color=col,s=20,zorder=3)
    ax.annotate('$'+label+'$',(x,y),(-12 if x==0 else 5,-9 if y==0 else 4),textcoords='offset points',color=col,size=11)
ax.set(xlim=(-3.25,4.7),ylim=(-3.2,3.2))
for x,y,s,col,d in [(0,0,'A',ink,(-17,-2)),(39,-52,'B',green,(-4,-15)),(72,135,'C',red,(-3,6))]:
    bx.scatter(x,y,color=col,s=23,zorder=3)
    bx.annotate('$'+s+"'$",(x,y),d,textcoords='offset points',color=col,size=11)
bx.plot([39,72],[-52,135],ls=(0,(3,3)),color=ink,lw=1)
bx.plot([0,39],[0,-52],color=green,lw=1.8)
bx.plot([0,72],[0,135],color=red,lw=1.8)
for x,y,t,col in [(0,-36,'65',green),(7,75,'153',red),(110,39,r'11\sqrt{298}',ink)]:
    bx.text(x,y,'$'+t+'$',color=col,ha='center',va='center',size=11)
bx.set(xlim=(-75,165),ylim=(-83,157))
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.02)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
