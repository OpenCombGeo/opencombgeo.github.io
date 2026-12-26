from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
w=1/8;q=1/4;r=np.sqrt(1/4+w*w)/2;a=np.sqrt(q*q-3*w*w/4);A=.5-a
g=lambda x:np.sqrt(r*r-x*x)
k=w/(2*(q-a))
x=np.linspace(a,A,801)
h=lambda x:np.where((x>a)&(x<q),.005*np.sin(np.pi*(x-a)/(q-a))**4,0)
cap=lambda x:np.where(x<=q,g(np.minimum(x,q)),w-g(np.minimum(.5-x,q)))
fig,ax=plt.subplots(figsize=(7,2.95))
fig.subplots_adjust(left=.12,bottom=.18,right=.96,top=.94)
ax.axvline(q,ls=(0,(3,3)),color='#aab8bb',lw=1)
ax.plot(x,cap(x),'#204b51',lw=2,label='Four-cap optimizer')
ax.plot(x,cap(x)+np.where(x<=q,-h(x),h(.5-x)),'#bc5a39',lw=1.6,ls=(0,(3,2)),label='A perturbed optimizer')
ax.plot(x,k*(A-x),'#7a6296',lw=1.5,ls=(0,(2,2)),label='Convex optimizer')
ax.set(xlim=(a-.002,A+.002),ylim=(-.005,.134),xticks=[a,q,A],yticks=[0,w/2,w])
ax.set_xticklabels(['$a$','$1/4$','$1/2-a$'])
ax.set_yticklabels(['0','$w/2$','$w$'])
ax.spines[['top','right']].set_visible(False)
ax.spines[['bottom','left']].set_color('#aab7b7')
ax.tick_params(length=0)
ax.legend(frameon=False, loc='upper right', fontsize=9)
for f in ('pdf','svg'):fig.savefig(Path(__file__).with_name('torus-shapes.'+f),bbox_inches='tight',pad_inches=.05)
