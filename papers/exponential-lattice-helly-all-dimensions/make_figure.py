from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
d,h=4,2
i=np.arange(d+1)
offset=np.maximum(0,2*d*(h-i))
n=offset[:,None]+2*(i[:,None]-h)*i[None,:]
q=offset+i*i-h*h
b=n+q[None,:]-np.diag(n)[None,:]-q[:,None]
assert np.array_equal(b,-(i[:,None]-i[None,:])**2)
assert (n>=0).all() and (n[h]==0).all() and q[h]==0 and (q>=0).all()
fig,axes=plt.subplots(1,2,figsize=(8.1,3.8))
fig.subplots_adjust(left=.085,right=.93,bottom=.18,top=.81,wspace=.50)
for ax,mat,title in zip(axes,[n,b],['Augmented vertex exponents','Scaled exponents']):
    for row in i:
        for col in i:
            fill=('#d7ebd8' if row==col else '#e5e9f1' if ax is axes[1] else '#f7f8fa')
            if ax is axes[0] and row==h: fill='#f4e3ba'
            ax.add_patch(plt.Rectangle((col-.5,row-.5),1,1,facecolor=fill,edgecolor='#a0a9b5',linewidth=.65))
            ax.text(col,row,str(int(mat[row,col])).replace('-','−'),ha='center',va='center',fontsize=12,color='#202a36')
    ax.set(xlim=(-.5,4.5),ylim=(4.5,-.5),xticks=i,yticks=i,aspect='equal',xlabel='vertex index j',ylabel='coordinate rank i')
    ax.tick_params(length=0,pad=4)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.set_title(title, fontsize=11,pad=10,fontweight='medium')
for row in i:
    axes[1].text(4.85,row,f'{q[row]}',ha='left',va='center',fontsize=11,color='#245b37')
axes[1].text(4.85,-.68,'q',ha='left',va='center',fontsize=11,color='#245b37',fontstyle='italic')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
