"""Draw exact-input geometry; numeric rendering only, not the proof certificate."""
from pathlib import Path
import json,zipfile,math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
with zipfile.ZipFile(root/'verification.zip') as f:d=json.loads(f.read('certificate.json'))
P=np.array(d['vertices'])/d['scale'];g=np.sqrt(3.0);r=g/9; q=g/6;rot=lambda z,a:z*np.exp(1j*a)
Q=np.array([57,46+6j*g,25+16j*g]);U=np.concatenate([rot(Q,s*2*np.pi/3) for s in range(3)]+[rot(Q[1:].conj(),s*2*np.pi/3) for s in range(3)])*3/560;U=U[np.argsort(np.angle(U))]; y=np.linspace(q,.5,120);up=y-r+1j*(.25-y**2);M=np.concatenate([rot(z,i*2*np.pi/3) for i in range(3) for z in [up,up.conj()]]);M=M[np.argsort(np.angle(M))]
navy='#262f46';teal='#007671';orange='#ad431d';gray='#777777';plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8.9,'axes.spines.right':False,'axes.spines.top':False})
fig,axs=plt.subplots(1,3,figsize=(8.8,2.95),gridspec_kw={'width_ratios':[1,1,1.08]});a,b,c=axs
for ax,z in [(a,U),(b,M)]:
 ax.set_aspect('equal');ax.axis('off');ax.set(xlim=(-.257,.345),ylim=(-.31,.31))
for i in range(3):
 s=rot(.29,i*2*np.pi/3);a.plot([0,s.real],[0,s.imag],lw=.6,color='#c4c6c6',ls='--',zorder=0)
a.fill(U.real,U.imag,facecolor='#e5f1ef',edgecolor=teal,lw=1.5);a.plot(U.real,U.imag,'.',ms=2.7,color=teal);U0=Q*3/560;a.scatter(U0.real,U0.imag,c=orange,s=15,zorder=3)
for i, zz in enumerate(U0):a.annotate('ABC'[i],(zz.real,zz.imag),xytext=((5,1) if i==0 else (3,5)),textcoords='offset points',fontsize=8,color=orange)
b.fill(P[:,0],P[:,1],facecolor='#e5f1ef',edgecolor=teal,lw=1.4);b.plot(np.r_[M.real,M.real[0]],np.r_[M.imag,M.imag[0]],ls=(0,(3,1.7)),lw=1.1,color=orange)
t=np.linspace(0,np.pi/3,380);p=P[:,0]+1j*P[:,1];dP=np.max((p[:,None]*np.exp(-1j*t)).real,axis=0);h=[]
for t0 in t:
 leads=[]
 for b0 in range(3):
  u=abs(math.cos(t0+np.pi/2+b0*2*np.pi/3));v=math.sin(t0+np.pi/2+b0*2*np.pi/3);z=np.clip(v/(2*max(u,1e-14)),q,.5);leads.append(u*(.25-z*z)+v*(z-r))
 h.append(max(leads))
c.axhline(0,color='#899394',lw=.8);c.fill_between(np.degrees(t),1000*(dP-np.array(h)),0,color='#cce3df');c.plot(np.degrees(t),1000*(dP-np.array(h)),lw=1.3,color=teal);c.set(xlabel='Normal direction (degrees)',xlim=(0,60),xticks=[0,20,40,60]);c.set_ylabel(r'$10^3(h_P-h_M)$',fontsize=10)
for ax,ti in zip(axs,['Three generating points','Two boundaries','Support difference']):ax.set_title(ti,fontsize=9.5,pad=4,fontweight='semibold',color=navy)
fig.subplots_adjust(left=.018,right=.99,top=.88,bottom=.18,wspace=.25);fig.savefig(root/'figure-1.pdf',metadata={'Title':'Two universal translation covers','Author':'Alexander Tolmachev'});fig.savefig(root/'figure-1.png',dpi=215,facecolor='white');plt.close(fig)
