"""Plot the two-dimensional simplex construction; the drawing is not a certificate."""
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
az=np.linspace(0,2*np.pi,1000,endpoint=False); V=np.column_stack((np.cos(az),np.sin(az)))
S=np.array([[2.,0.],[-1.,np.sqrt(3)],[-1.,-np.sqrt(3)]]); tau=.40
St=(1-tau)*S+tau*S[0]; cloud=np.vstack((St,V)); K=cloud[ConvexHull(cloud).vertices]
Q=V/np.maximum(1,(V@St.T).max(1))[:,None]; D=-S/2
blue='#375d7a';teal='#087d74';mist='#c5e1dc';grey='#87949f';ink='#253845'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1.26,1]})
def boundary(ax,W,**kw):
 W=np.row_stack((W,W[0]));ax.plot(*W.T,**kw)
for ax in [a,b]:
 ax.set_aspect('equal');ax.axis('off');ax.plot([0],[0],'.',ms=4,color=ink,zorder=8)
a.fill(*K.T,color=mist,zorder=0); boundary(a,S,color=grey,ls='--',lw=1);boundary(a,K,color=teal,lw=1.5)
boundary(a,V,color=blue,lw=.9);boundary(a,St,color=teal,lw=1.1)
a.axvline(0,.15,.85,color=grey,lw=.65,ls=':');a.text(-.4,.15,'B',color=blue);a.text(.86,.12,r'$S_t$',color=teal)
a.text(2.07,-.04,r'$z_1$',color=ink);a.text(-1.18,1.67,'S',color=grey);a.set_xlim(-1.38,2.40);a.set_ylim(-1.85,1.85)
a.set_title('A. John position',loc='left',fontsize=10,color=ink,fontweight='semibold')
b.fill(*Q.T,color=mist,zorder=0);boundary(b,V,color=grey,ls='--',lw=1);boundary(b,Q,color=teal,lw=1.5)
boundary(b,D,color=blue,lw=1.0);b.axvline(0,.12,.87,color=grey,lw=.65,ls=':');b.text(-.3,.12,'D',color=blue);b.text(-.69,.55,'Q',color=teal);b.set_xlim(-1.17,1.15);b.set_ylim(-1.09,1.09)
b.set_title('B. Löwner position',loc='left',fontsize=10,color=ink,fontweight='semibold')
fig.subplots_adjust(left=.025,right=.975,bottom=.025,top=.85,wspace=.25)
fig.savefig(p/'figure-1.pdf',metadata={'Author':'Alexander Tolmachev','Title':'A simplex contracted toward one vertex and the polar of its ball hull'})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white');plt.close(fig)
