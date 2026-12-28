"""Draw the deterministic schematic for the sparse harmonic and torsion constructions."""
from pathlib import Path
import datetime
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11,
    'mathtext.fontset': 'dejavusans', 'pdf.fonttype': 42,
})
ink = '#263746'
blue = '#35688b'
orange = '#b75b3b'
green = '#47806a'
gray = '#d4dfe3'
fig = plt.figure(figsize=(10.7,3.55), facecolor='white')
gs = fig.add_gridspec(1,2,width_ratios=[1.54,1],wspace=.14)
ax = fig.add_subplot(gs[0,0]); ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-1.32,6.42); ax.set_ylim(-1.58,1.88)
fig.text(.04,.93,'(a) Sparse harmonic selection',weight='bold',color=ink,fontsize=12)
t=np.linspace(0,2*np.pi,360)
for center,k,label in [(0,1,'original'),(2.55,4,'frequency 4'),(5.1,5,'frequency 5')]:
    a=0.07*k
    ax.plot(center+.87*np.cos(t),.87*np.sin(t),color=gray,lw=2.2)
    ax.plot([center],[0],'.',color='#a0b0b7',ms=4)
    theta=np.linspace(0,2*np.pi*a,100)
    ax.plot(center+.87*np.cos(theta),.87*np.sin(theta),color=blue,lw=3.0,solid_capstyle='round')
    ax.plot(center+.87,.0,'o',color=orange,ms=6.5,zorder=3)
    ax.plot(center+.87*np.cos(2*np.pi*a),.87*np.sin(2*np.pi*a),'o',color=blue,ms=6.5,zorder=3)
    ax.text(center,-1.15,label,ha='center',color=ink,fontsize=10)
    ax.text(center,-1.42,rf'$\rho={a:.2f}$',ha='center',color=blue,fontsize=11)
for x in [1.12]:
    ax.annotate('',(x+.29,0),(x,0),arrowprops={'arrowstyle':'->','color':'#6e7c84','lw':1.4})
ax = fig.add_subplot(gs[0,1]); ax.set_aspect('equal'); ax.axis('off')
ax.set_xlim(-1.45,1.55); ax.set_ylim(-1.38,1.8)
fig.text(.64,.93,'(b) Perturbing torsion',weight='bold',color=ink,fontsize=12)
ax.plot(np.cos(t),np.sin(t),color=gray,lw=2.2)
q=5; e=.025
for j in range(1,q):
    ang=2*np.pi*j/q
    arc=np.linspace(ang-2*np.pi*e,ang+2*np.pi*e,50)
    ax.plot(np.cos(arc),np.sin(arc),color=orange,lw=6,solid_capstyle='round')
    ax.plot(np.cos(ang),np.sin(ang),'o',color='white',mec=orange,mew=1.5,ms=5,zorder=4)
    ax.text(1.13*np.cos(ang),1.13*np.sin(ang),'$'+str(j)+'/5$',ha='center',va='center',fontsize=9,color=orange)
ax.plot(1,0,'o',color=ink,ms=5)
ax.text(1.11,0,'0',va='center',color=ink,fontsize=10)
# Independent interval of length .16 < .2-.025 centered at zero, drawn inside circle.
arc=np.linspace(-2*np.pi*.08,2*np.pi*.08,60)
ax.plot(.86*np.cos(arc),.86*np.sin(arc),color=green,lw=4.5,solid_capstyle='round')
ax.annotate('independent arc', xy=(.86,0),xytext=(0.04,-.35),fontsize=9.8,color=green,
            arrowprops={'arrowstyle':'-','color':green,'lw':1.2},ha='center')
ax.text(0,-1.35,'orange: allowed neighborhoods of $D$',ha='center',fontsize=9.5,color=orange)
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.96)
stamp=datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)
fig.savefig(out/'circle-graph-construction.pdf',bbox_inches='tight',pad_inches=.05,
            metadata={'Title':'Sparse harmonic selection and perturbed torsion','CreationDate':stamp,'ModDate':stamp})
fig.savefig(out.parent/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,
            metadata={'Title':'Sparse harmonic selection and perturbed torsion'})
plt.close(fig)
