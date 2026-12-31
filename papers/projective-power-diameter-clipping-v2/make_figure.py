from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parent
h=np.pi/2;L=h/2;a=.55*L
x=np.linspace(0,h,300)
fig,ax=plt.subplots(figsize=(6,3.8))
ax.plot(x,x,'--',color='#777777',label='unmodified radius')
ax.plot(x,np.ones_like(x)*L,':',lw=2,color='#ac4f30',label='constant profile')
ax.plot(x,np.clip(x,L-a,L+a),lw=2.8,color='#204a48',label='clipped ramp')
ax.set(xticks=[0,L-a,L,L+a,h],xticklabels=['0','$L-a$','$L$','$L+a$','$h$'],yticks=[0,L-a,L,L+a,h],yticklabels=['0','$L-a$','$L$','$L+a$','$h$'],xlabel='Angular radius',ylabel='Profile value',xlim=(0,h),ylim=(0,h))
ax.spines[['top','right']].set_visible(False)
ax.legend(loc='upper left',frameon=False)
fig.tight_layout()
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
