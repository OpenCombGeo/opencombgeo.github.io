from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":9,"pdf.fonttype":42})
theta=np.linspace(-np.pi,np.pi,4001)
def angle_dist(a,b):
    return np.abs(np.angle(np.exp(1j*(a-b))))
def bump(a,b,flat,width):
    z=(angle_dist(a,b)-flat)/(width-flat)
    z=np.clip(z,0,1)
    return 0.5*(1+np.cos(np.pi*z))
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7),gridspec_kw={"width_ratios":[1.05,1]},layout="constrained")
ax=axs[0]
marker_color="#95513e"
frame_colors=["#1d6a80","#75649c"]
ax.plot(np.cos(theta),np.sin(theta),color="#24323d",lw=1.35)
for a in [np.deg2rad(40),np.deg2rad(50)]:
    for s in [0,np.pi]:
        aa=np.linspace(a+s-.045,a+s+.045,70)
        ax.plot(np.cos(aa),np.sin(aa),color=marker_color,lw=3.0,solid_capstyle="round")
        ax.plot([.83*np.cos(a+s),1.04*np.cos(a+s)],[.83*np.sin(a+s),1.04*np.sin(a+s)],color=marker_color,lw=1)
for color,angle in zip(frame_colors,[-14,13]):
    for i in range(4):
        a=np.deg2rad(angle+i*90)
        aa=np.linspace(a-.055,a+.055,70)
        ax.plot(np.cos(aa),np.sin(aa),color=color,lw=3.0,solid_capstyle="round")
        ax.plot([0,np.cos(a)],[0,np.sin(a)],color=color,lw=.90,alpha=.90)
ax.scatter([0],[0],s=9,color="#242424",zorder=4)
ax.set(xlim=(-1.12,1.12),ylim=(-1.12,1.12),aspect="equal")
ax.axis("off")
handles=[Line2D([0],[0],color=marker_color,lw=1.5,label="marker"),Line2D([0],[0],color=frame_colors[0],lw=1.4,label=r"$E_{j,+}$"),Line2D([0],[0],color=frame_colors[1],lw=1.4,label=r"$E_{j,-}$")]
ax.legend(handles=handles,loc="lower center",bbox_to_anchor=(.5,-.075),ncol=3,frameon=False,handlelength=1.0,columnspacing=.8,fontsize=8)
ax=axs[1]
a=np.linspace(-.71,.71,1001)
rr=1-.012*bump(a,0,.24,.64)
ax.plot(np.cos(a),np.sin(a),ls=(0,(3,3)),lw=.8,color="#a4a4a4")
ax.plot(rr*np.cos(a),rr*np.sin(a),color="#24323d",lw=1.8)
r=.988
ax.plot([r,r],[-.65,.65],color="#5e5e5e",ls=(0,(4,3)),lw=1)
ax.plot([.56,1.055],[0,0],color="#1d6a80",lw=1.15)
q=.19
ax.plot([.56*np.cos(q),1.035*np.cos(q)],[.56*np.sin(q),1.035*np.sin(q)],color="#75649c",lw=1.15)
ax.scatter([r,r*np.cos(q)],[0,r*np.sin(q)],s=15,color=["#1d6a80","#75649c"],zorder=5)
ax.text(1.065,-.045,r"$u$",color="#1d6a80",ha="left")
ax.text(1.035*np.cos(q)+.014,1.035*np.sin(q)+.022,r"$q$",color="#75649c",ha="left")
ax.annotate(r"$r_xu$",(r,0),(.77,-.13),arrowprops={"arrowstyle":"-","lw":.7,"color":"#333333"},ha="center")
ax.annotate(r"$r_xq$",(r*np.cos(q),r*np.sin(q)),(.75,.35),arrowprops={"arrowstyle":"-","lw":.7,"color":"#333333"},ha="center")
ax.text(r,-.68,"support line",ha="center",va="top",fontsize=8)
ax.set(xlim=(.54,1.14),ylim=(-.76,.76),aspect="auto")
ax.axis("off")
fig.savefig(p/"figure-1.pdf",bbox_inches="tight",metadata={"Creator":"Matplotlib","CreationDate":None,"ModDate":None})
fig.savefig(p/"figure-1.png",dpi=240,bbox_inches="tight",metadata={"Software":"Matplotlib"})
