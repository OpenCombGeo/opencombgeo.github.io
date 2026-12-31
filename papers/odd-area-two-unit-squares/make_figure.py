"""Odd coverage for the optimal seven shifts, coordinates in thirds."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from fractions import Fraction
shifts=[0,1,3,4,5,7,8]
counts=[sum(s<=j<s+3 or s+5<=j<s+8 for s in shifts) for j in range(16)]
assert [i for i,n in enumerate(counts) if n%2]==[0,15]
fig,ax=plt.subplots(figsize=(8,3.8))
fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(-2.3,16.3),ylim=(-2.6,8.6));ax.axis('off')
navy='#193951';blue='#217b92';amber='#c95322'
def label(x,y,t,align='center',color=navy,bold=False,size=12):
 ax.text(x,y,t,va='center',ha=align,fontsize=size,fontweight='bold' if bold else 'normal',color=color)
def box(x,y,w,c):ax.add_patch(Rectangle((x,y-.33),w,.66,fc=c))
for i in range(17):
 ax.plot([i,i],[-1.9,7.6],lw=.85,color='#c5d5dc' if i%3==0 else '#e6edf1',zorder=-1)
label(-.32,8.1,'Shift','right',bold=True)
label(0,8.1,'First interval',align='left',color=blue,bold=True)
label(7.6,8.1,'Second interval',align='left',color=navy,bold=True)
for k,s in enumerate(shifts):
 y=7-k
 label(-.32,y,str(Fraction(s,3)),'right')
 box(s,y,3,blue);box(s+5,y,3,navy)
 ax.plot([s+3,s+5],[y,y],ls=':',lw=1.2,color='#9aacb7')
label(-.32,-.17,'Count','right',bold=True)
for i,n in enumerate(counts):
 label(i+.5,-.17,str(n),color=amber if n%2 else navy,bold=n%2)
 if n%2:box(i,-1.23,1,amber)
label(-.32,-1.23,'Odd','right',color=amber,bold=True)
for i in [0,1,3,6,9,12,15,16]:label(i,-2.16,str(Fraction(i,3)),size=10)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220)
