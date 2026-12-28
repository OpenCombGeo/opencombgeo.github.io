"""Illustrate the exact threshold-column identity at p=1."""
import os
from pathlib import Path
from datetime import datetime, timezone
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).parent/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'stix','pdf.fonttype':42})
p=Path(__file__).parent
fig, (a,b) = plt.subplots(1,2,figsize=(6.3,2.4),gridspec_kw={'width_ratios':[1.6,1]})
t=np.array([0,.25,.65,1.]); mid=(t[:-1]+t[1:])/2
Q=(t[:,None]>mid[None,:]).astype(float); H=Q-Q.mean(axis=0)
z=H@np.diff(t)
cmap=LinearSegmentedColormap.from_list('centred',['#345782','#f5f5f5','#d28b37'])
a.pcolormesh(t,np.arange(5),H,cmap=cmap,vmin=-.75,vmax=.75,edgecolors='white',linewidth=1.6)
a.set_yticks(np.arange(4)+.5,[r'$t_1$',r'$t_2$',r'$t_3$',r'$t_4$'])
a.invert_yaxis();a.set_xticks(t,[r'$0$',r'$1/4$',r'$13/20$',r'$1$'])
for i in range(4):
 for j in range(3):
  v=H[i,j]; n=int(round(v*4)); fmt={-3:r'$-3/4$',-2:r'$-1/2$',-1:r'$-1/4$',1:r'$1/4$',2:r'$1/2$',3:r'$3/4$'}[n]
  a.text(mid[j],i+.5,fmt,ha='center',va='center',color='white' if abs(v)>.49 else '#243445',fontsize=11)
a.set_title(r'Centered threshold columns $h(s)$',pad=8)
a.set_xlabel(r'$s$');a.tick_params(length=0)
for sp in a.spines.values():sp.set_visible(False)
b.barh(np.arange(4),z,color=['#345782' if v<0 else '#d28b37' for v in z],height=.62)
b.axvline(0,color='#586571',linewidth=.8)
b.set_xlim(-.60,.60);b.set_ylim(3.5,-.5);b.set_yticks(np.arange(4),[])
b.set_xticks([-.5,0,.5],[r'$-1/2$',r'$0$',r'$1/2$'])
b.set_title(r'$z=\int_0^1 h(s)\,ds$',pad=8)
b.tick_params(axis='both',length=0)
for sp in b.spines.values():sp.set_visible(False)
fig.tight_layout(pad=.7,w_pad=1.6)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
plt.close(fig)
