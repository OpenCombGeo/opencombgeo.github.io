from pathlib import Path
from math import comb
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import colors
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,(ax,ax2)=plt.subplots(1,2,figsize=(7.1,2.52),layout='constrained')
phi=np.linspace(-np.pi,np.pi,401)
theta=np.linspace(-np.pi/2,np.pi/2,201)
P,T=np.meshgrid(phi,theta)
b=(np.cos(T)**4)*(np.cos(P)**2)*(np.sin(P)**2)*(np.sin(T)**2)
im=ax.imshow(b,origin='lower',extent=(-np.pi,np.pi,-np.pi/2,np.pi/2),aspect='auto',cmap='YlGnBu',norm=colors.Normalize(0,1/27),interpolation='bilinear')
for lon in (-np.pi/2,0,np.pi/2):ax.axvline(lon,color='#333333',lw=.65)
ax.axhline(0,color='#333333',lw=.65)
ax.set_xticks([-np.pi,-np.pi/2,0,np.pi/2,np.pi],['−π','−π/2','0','π/2','π'])
ax.set_yticks([-np.pi/2,0,np.pi/2],['−π/2','0','π/2'])
ax.set(xlabel='Longitude',ylabel='Latitude',title='Width difference')
cb=fig.colorbar(im,ax=ax,shrink=.86,pad=.02,ticks=[0,1/27]);cb.ax.set_yticklabels(['0','1/27']);cb.set_label(r'$x_1^2 x_2^2 x_3^2$',rotation=90)
d=np.arange(1,65);a=np.array([i*comb(i-1,(i-1)//2)/(2**(i-1)) for i in range(1,65)],dtype=float)
ax2.plot(d,a,label=r'$a_d$ (exact)',color='#176B87',lw=2.2)
ax2.plot(d,np.sqrt(2*d/np.pi),':',label=r'$\sqrt{2d/\pi}$',color='#303030',lw=1.6)
ax2.plot(d,a/d**.25,'--',label=r'$a_d/d^{1/4}$',color='#B97026',lw=1.8)
ax2.axhline(1,lw=.7,color='#aaaaaa')
ax2.set(xlabel='Dimension',ylabel='Mass comparison ratio',xlim=(1,64),ylim=(0,7),title='Exact ratio and a lower bound')
ax2.legend(loc='upper left',frameon=False)
ax2.grid(alpha=.15)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight')
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
