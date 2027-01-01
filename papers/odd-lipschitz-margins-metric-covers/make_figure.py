"""Section of the cone clamp at a sample point; requires matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Sans','pdf.fonttype':42})
navy,teal,rust,grey = '#15385e','#057a73','#ac4620','#637b91'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4))
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.04)
for ax,a,c,name in zip(axs,[1.9,-.35],[2.5,1.35],[r'a>b',r'-b<a<0']):
    ax.set(xlim=(-.88,3.54),ylim=(-1.95,3.45))
    ax.axis('off')
    ax.fill_between([0,3.34],-1,1,color='#fbe9dd')
    ax.plot([0,0],[-1.42,3.07],color=grey,lw=.8)
    ax.annotate('',(3.43,0),(0,0),arrowprops=dict(arrowstyle='->',lw=.8,color=grey))
    def label(x,y,t,k=navy,sz=13):
        ax.text(x,y,'$'+t+'$',ha='center',va='center',color=k,fontsize=sz)
    for y,t in [(-1,'-b'),(1,'b')]:
        ax.plot([0,3.28],[y,y],ls='--',color=rust,lw=.85)
        label(-.23,y,t,rust)
    label(3.29,-.29,'t',grey)
    label(2.42,2.75,name,navy,16)
    for h,s,t,k in [(a,-1,'a',teal),(c,1,'c',navy)]:
        end=min(3.17,3.06-h if s==1 else h+1.42)
        ax.plot([0,end],[h,h+s*end],color=k,lw=2)
        label(-.21,h,t,k)
    for x,t in ([(a-1,'a-b'),(a+1,'a+b')] if a>0 else [(a+1,'a+b')]):
        y=a-x
        ax.plot([x,x],[-1.42,y],ls=':',color=grey,lw=.95)
        ax.scatter(x,y,s=28,color=teal,zorder=3)
        label(x,-1.69,t)
for ext in ('pdf','png'):
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=300,
                metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
