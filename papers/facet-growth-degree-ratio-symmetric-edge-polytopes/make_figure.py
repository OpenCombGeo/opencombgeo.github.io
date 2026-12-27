from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':8,'axes.spines.top':False, 'axes.spines.right':False,'axes.labelcolor':'#233338','xtick.color':'#3e4a4b','ytick.color':'#3e4a4b','pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.55,2.1),gridspec_kw={'width_ratios':[1.06,1]})
fig.subplots_adjust(left=.084,bottom=.245,top=.88,right=.99,wspace=.31)
teal='#17635e'; light='#a8bbb7'; dark='#24474a'
u=np.linspace(.5,1,400); star=np.log(4)/np.log(6)
ax.plot(u,6**(u/2),lw=1,ls='--',color=light)
ax.plot(u,np.full_like(u,2),lw=1,ls='--',color=light)
ax.plot(u,np.maximum(2,6**(u/2)),lw=2.2,color=teal)
ax.plot([star,star],[1.81,2],lw=.8,ls=':',color=dark)
ax.scatter(star,2,s=18,color=teal,zorder=4)
ax.set(xlim=(.5,1),ylim=(1.81,2.51),xticks=[.5,star,1],xticklabels=['1/2',r'$\log 4/\log 6$','1'],yticks=[2,np.sqrt(6)],yticklabels=['2',r'$\sqrt{6}$'],xlabel=r'Degree-ratio parameter $R/(1+R)$')
ax.set_title('Optimal exponential rate',fontsize=9,pad=5)
ax.spines[['left','bottom']].set_color('#879b98'); ax.tick_params(length=2.5)
top=np.array([[-.9,.86],[.9,.86]]); bottom=np.array([[-1.85,-.22],[-1.3,-.22],[-.275,-.22],[.275,-.22],[1.3,-.22],[1.85,-.22]])
for x,y in top:
    for xx,yy in bottom: bx.plot([x,xx],[y,yy],color='#b4c1bf',lw=.72,zorder=0)
for i in [0,2,4]: bx.plot(bottom[i:i+2,0],bottom[i:i+2,1],color=teal,lw=2.1,zorder=1)
for x,y in top:
    bx.scatter(x,y,facecolor='white',edgecolor=dark,s=26,zorder=2);bx.text(x,y+.13,'0',va='bottom',ha='center',color=dark)
for (x,y),lab in zip(bottom,['−1','−1','0','+1','+1','0']):
    bx.scatter(x,y,facecolor='white' if lab=='0' else teal,edgecolor=dark,s=26,zorder=2); bx.text(x,y-.13,lab,va='top',ha='center',color=dark)
bx.set(xlim=(-2.04,2.04),ylim=(-.69,1.3));bx.axis('off');bx.set_title('Matching joined to independent vertices',fontsize=9,pad=5)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')

