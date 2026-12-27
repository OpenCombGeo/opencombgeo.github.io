from pathlib import Path
import numpy as np
from scipy.integrate import quad
from matplotlib import pyplot as plt
from matplotlib.patches import Circle
p=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'axes.linewidth':.7,'savefig.dpi':230})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'width_ratios':[.75,1.3]})
fig.subplots_adjust(left=.025,right=.98,bottom=.22,top=.88,wspace=.31)
teal='#075e5a'; orange='#9f4e20'; dark='#203238'
ax.add_patch(Circle((0,0),1,edgecolor='#859b9a',facecolor='#f6faf9',lw=1))
U=np.array([.78,.626]); U/=np.linalg.norm(U); v=np.array([.2,-.37]);q=np.sqrt(1-np.dot(v,v)+np.dot(v,U)**2)-np.dot(v,U); x=q*U; y=x+v
for P,Q,style,color in [(np.zeros(2),x,'-',dark),(v,y,'-',teal),(np.zeros(2),v,'--',orange),(x,y,'--',orange)]: ax.plot([P[0],Q[0]],[P[1],Q[1]],ls=style,lw=1.35,color=color)
for P,lab,offs in [(np.zeros(2),'O',(-.12,-.09)),(v,r'$tS_\varepsilon$',(-.09,-.17)),(x,r'$x$',(-.09,.10)),(y,r'$y$',(.055,-.02))]:
 ax.plot(*P,'o',ms=3,mec=dark,mfc=dark);ax.text(*(P+offs),lab,color=dark)
ax.set(xlim=(-1.05,1.23),ylim=(-1.05,1.05),aspect='equal');ax.axis('off');ax.set_title('A translated ray',fontsize=10,color=dark)
N=4; alpha=np.pi/(2*N); rho=np.sin(alpha); ts=np.linspace(0,rho,180);R2=16/3;a=2.
def pencil(t):
 if t==0:return 1.
 if t>=rho:return 0.
 lo=np.arcsin(t)
 return quad(lambda u:np.sqrt(max(0,1-(t/np.sin(u))**2)),lo,alpha,epsabs=1e-10)[0]/alpha
d=np.sqrt(1-ts**2*(R2-a*a)); bound=(d-ts*a)**2/d
bx.plot(ts,bound,color=teal,lw=2.2,label='Tetrahedron: lower bound')
bx.plot(ts,[pencil(t) for t in ts],color=orange,lw=1.5,ls='--',label='Regular pencil: exact')
bx.spines[['top','right']].set_visible(False);bx.grid(axis='y',color='#d9e3e1',linewidth=.6);bx.set_ylim(-.014,1.035);bx.set_xlim(0,rho+.008);bx.set_xlabel('Projection threshold');bx.set_ylabel('Missed fraction');bx.set_xticks([0,.1,.2,.3,rho],['0','.1','.2','.3',r'$\rho_4$'])
bx.set_yticks([0,.25,.5,.75,1]);bx.legend(loc='upper right',frameon=False,fontsize=8,handlelength=1.9);bx.set_title('Four normals on the two-sphere',fontsize=10,color=dark)
for ext in ['pdf','png']:fig.savefig(p/('figure-1.'+ext),bbox_inches='tight',pad_inches=.05)
