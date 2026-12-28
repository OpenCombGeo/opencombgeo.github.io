"""Reproduce the two-panel spherical touching-chain schematic."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
blue='#355c7d'; colors=['#355c7d','#287c78','#b35a45','#8474a1']
fig, (ax,bx)=plt.subplots(1,2,figsize=(10.1,3.55),gridspec_kw={'width_ratios':[1.12,1]})
# Great-circle arcs in a fixed illustrative radii list.
a=np.array([.22,.31,.26,.29]); S=a.sum(); endpoints=np.r_[-S,-S+2*np.cumsum(a)]
centers=(endpoints[:-1]+endpoints[1:])/2
xy=lambda t:(np.sin(t),np.cos(t))
ax.set_aspect('equal');ax.axis('off');ax.set_title('Ordered touching chain',weight='bold',pad=10)
t=np.linspace(-1.32,1.32,300);ax.plot(*xy(t),color='#b9c3cf',lw=1.2)
for i in range(len(a)):
 t=np.linspace(endpoints[i],endpoints[i+1],80);ax.plot(*xy(t),color=colors[i],lw=6,solid_capstyle='butt')
 x,y=xy(centers[i]);ax.plot(x,y,'o',color=colors[i],mec='white',mew=.7,ms=6.5,zorder=4)
 ax.text(.83*x,.83*y,r'$p_'+str(i+1)+'$',ha='center',va='center',color=colors[i],fontsize=12)
for e in endpoints:
 x,y=xy(e);ax.plot(x,y,'o',mfc='white',mec='#59636d',mew=.8,ms=4.2,zorder=5)
for e,lab in [(endpoints[0],r'$\gamma(-S)$'),(endpoints[-1],r'$\gamma(S)$')]:
 x,y=xy(e);ax.text(1.11*x,1.13*y,lab,ha='center',va='bottom',fontsize=11)
ax.plot([0,0],[.17,.65],ls=':',lw=.9,color='#98a3ad')
ax.text(0,.15,r'$\gamma(0)$ direction',color='#6b7782',ha='center',va='top',fontsize=9)
ax.text(0,-.045,r'arc length $2S$',ha='center',fontsize=10)
ax.set_xlim(-1.22,1.22);ax.set_ylim(-.12,1.2)
# Actual longitude and latitude of the bent first center in the equatorial
# reference plane. Great-circle segment drawn by spherical interpolation.
bx.set_title('Bend at the first touching pair',weight='bold',pad=10)
L=.90; theta=.42; l3=.80
p2=np.array([1.,0.,0.]);p1old=np.array([np.cos(L),-np.sin(L),0.])
p1=np.array([np.cos(L),-np.sin(L)*np.cos(theta),np.sin(L)*np.sin(theta)])
p3=np.array([np.cos(l3),np.sin(l3),0.])
def chart(v):
 return np.arctan2(v[...,1],v[...,0]),np.arcsin(v[...,2])
def arc(v,w):
 d=np.arccos(np.clip(v@w,-1,1));t=np.linspace(0,1,100)[:,None]
 return (np.sin((1-t)*d)*v+np.sin(t*d)*w)/np.sin(d)
bx.axhline(0,color='#9da7b2',lw=.8,ls='--')
bx.plot(*chart(arc(p1,p2)),color=colors[0],lw=2.1)
bx.plot(*chart(arc(p2,p3)),color=colors[1],lw=2.1)
bx.plot(*chart(arc(p1old,p1)),color='#a0a9b5',ls=':',lw=1.15)
bx.plot(*chart(p1old),'o',mfc='white',mec=colors[0],ms=6)
for i,(v,c) in enumerate([(p1,colors[0]),(p2,colors[1]),(p3,colors[2])]):
 x,y=chart(v);bx.plot(x,y,'o',color=c,ms=7,zorder=5)
 bx.annotate([r'$p_1(\theta)$',r'$p_2$',r'$p_3$'][i],(x,y),xytext=(0,12 if i==0 else -18),textcoords='offset points',ha='center',color=c,fontsize=12)
bx.annotate(r'$p_1(0)$',chart(p1old),xytext=(-4,-18),textcoords='offset points',ha='center',color=colors[0],fontsize=11)
bx.text(-.36,.23,r'$d(p_1,p_2)=a_1+a_2$',color=colors[0],ha='center',fontsize=10,bbox={'facecolor':'white','alpha':.88,'edgecolor':'none','pad':1.})
bx.text(.18,.48,'latitude',color='#6b7782',ha='center',fontsize=9)
bx.set_xlim(-1.08,1.04);bx.set_ylim(-.17,.58)
bx.set_xlabel('longitude on the reference great circle',fontsize=9,color='#6b7782')
bx.spines[['left','right','top']].set_visible(False)
bx.spines['bottom'].set_color('#c6cdd5');bx.set_xticks([]);bx.set_yticks([])
fig.subplots_adjust(left=.025,right=.975,bottom=.15,top=.88,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Creator':'OpenCombGeo','Producer':'Matplotlib'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
