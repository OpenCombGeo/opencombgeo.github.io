from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/ocg-disks132-fig')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).parent
fig,axes=plt.subplots(1,2,figsize=(7.1,3.2))
dark='#143e54';warm='#ae4c14';cool='#11776b';gray='#93a4aa'
def pt(t,r=1):
 t=np.deg2rad(t)
 return np.array([np.cos(t),np.sin(t)])*r
def ray(a,t,r,col,ls='-',lw=1.35):
 a.plot(*np.column_stack([np.zeros(2),pt(t,r)]),ls=ls,lw=lw,color=col)
def arc(a,x,y,r,col,lw=1):
 a.plot(*pt(np.linspace(x,y,120),r),color=col,lw=lw)
def label(a,t,r,txt,col,fontsize=11):
 a.text(*pt(t,r),txt,ha='center',va='center',color=col,fontsize=fontsize)
for a in axes:
 a.set(xlim=(-1.36,1.36),ylim=(-1.34,1.34),aspect='equal');a.axis('off')
 a.plot(0,0,'o',color=dark,ms=3,zorder=5)
a=axes[0]
arc(a,0,360,1,gray)
for i,t in enumerate([20,142,255],1):
 ray(a,t,1,dark)
 ray(a,t+180,1,warm,'--',1.2)
 a.plot(*pt(t,1),'o',color=dark,ms=4.5)
 a.plot(*pt(t+180,1),'o',mfc='white',mec=warm,ms=5)
 label(a,t,1.18,'$e_'+str(i)+'$',dark)
 label(a,t+180,1.18,'$-e_'+str(i)+'$',warm)
label(a,108,.17,'$O$',dark)
a=axes[1];a.set(xlim=(-.48,1.65))
arc(a,-56,56,1.16,gray)
for slope,txt in [(56,'$-e_j$'),(-56,'$-e_i$')]:
 ray(a,slope,1.16,warm,'--')
 a.plot(*pt(slope,1.16),'o',mfc='white',mec=warm,ms=5)
 label(a,slope,1.39,txt,warm)
ray(a,0,1.26,cool)
label(a,0,1.40,'$v$',cool,13)
a.plot(.87,0,'o',color=cool,ms=5)
a.text(.87,-.16,'$tv$',ha='center',color=cool,fontsize=12)
ray(a,29,1.23,dark)
label(a,29,1.37,'$u$',dark,13)
arc(a,0,29,.48,dark);arc(a,29,56,.67,warm)
label(a,14.5,.65,r'$\theta$',dark,12)
label(a,42.5,.84,r'$\beta$',warm,12)
label(a,180,.15,'$O$',dark)
fig.tight_layout()
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
