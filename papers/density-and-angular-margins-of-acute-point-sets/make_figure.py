from pathlib import Path
from datetime import datetime, timezone
import numpy as np
from scipy.special import betainc, betaincinv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':'#193133','axes.labelcolor':'#193133','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(6.55,2.50))
fig.subplots_adjust(left=.12,bottom=.24,right=.96,top=.96)
ts=np.linspace(0,4,201)
for d,color in [(10,'#788d7c'),(30,'#428879'),(100,'#15595c')]:
 a,b=(d-1)/2,.5
 r=np.arcsin(np.sqrt(betaincinv(a,b,2.**(1-d))))
 assert (r+max(ts)/(2*d))<np.pi/2
 cap=.5*betainc(a,b,np.sin(r+ts/(2*d))**2)
 yy=2.**(-d)/cap
 assert abs(yy[0]-1)<2e-12 and (np.diff(yy)<0).all()
 ax.plot(ts,yy,c=color,lw=1.5,label=f'd = {d}')
ax.plot(ts,np.exp(-np.sqrt(3)*ts/2),c='#253635',lw=1.4,dashes=(4,3),label='Limit')
ax.set_xlim(0,4);ax.set_ylim(0,1.02);ax.set_xticks([0,1,2,3,4]);ax.set_yticks([0,.25,.5,.75,1])
ax.set_xlabel('Rescaled angular margin,  t');ax.set_ylabel('Upper density')
ax.spines[['top','right']].set_visible(False)
ax.tick_params(color='#8b9997',labelcolor='#193133')
ax.legend(loc='upper right',ncol=2,fontsize=8,frameon=False)
meta={'Title':'Density bounds for a prescribed angular margin','Author':'Alexander Tolmachev'}
fig.savefig(p/'figure-1.pdf',metadata=dict(meta,CreationDate=datetime(2026,12,27,tzinfo=timezone.utc)))
fig.savefig(p/'figure-1.png',dpi=180,metadata=meta)
