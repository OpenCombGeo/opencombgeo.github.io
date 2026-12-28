"""Create the schematic artwork from the proof; no numerical experiment."""
import os
os.environ.setdefault("SOURCE_DATE_EPOCH","1798416000")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch
plt.rcParams["font.family"]="DejaVu Sans"
fig,ax=plt.subplots(1,2,figsize=(10,3.8))
a,b=ax
for x in ax:
 x.set_aspect("equal");x.axis("off")
 x.set_xlim(-2.2,2.2);x.set_ylim(-1.75,1.8)
a.set_title("Sunflower of inversion sets",fontsize=13,pad=2)
a.add_patch(Circle((0,0),.40,fc="#e0e5e9",ec="#364b5c",lw=1.5))
a.text(0,0,r"$C$",ha="center",va="center",fontsize=15)
for i,(px,py,angle,color) in enumerate([(0,1.0,90,"#81b5ad"),(-.96,-.55,210,"#9eb6d9"),(.96,-.55,330,"#e3b985")],1):
 a.add_patch(Ellipse((px,py),.9,.6,angle=angle,fc=color,ec="#364b5c",lw=1.3))
 a.plot([.42*px,.72*px],[.42*py,.72*py],color="#364b5c",lw=1.1,zorder=0)
 a.text(px,py,rf"$P_{i}$",ha="center",va="center",fontsize=13)
a.text(0,-1.47,r"$\mathcal{I}(w_i)=C\cup P_i$; core $C=\mathcal{I}(c)$",ha="center",fontsize=11.6)
b.set_title("Odd-diameter anticode",fontsize=13,pad=2)
for x,col in [(-.6,"#81b5ad"),(.6,"#9eb6d9")]:
 b.add_patch(Circle((x,0),1.25,fc=col,ec="#364b5c",lw=1.4,alpha=.43))
b.plot([-.6,.6],[0,0],color="#263b4d",lw=2)
b.scatter([-.6,.6],[0,0],s=25,color="#263b4d",zorder=4)
b.text(-.6,-.21,r"$c$",ha="center",va="top",fontsize=13)
b.text(.6,-.21,r"$cs$",ha="center",va="top",fontsize=13)
b.text(0,.12,"1",ha="center",va="bottom",fontsize=12)
b.text(-1.12,.8,r"$B_r(c)$",ha="center",fontsize=12)
b.text(1.12,.8,r"$B_r(cs)$",ha="center",fontsize=12)
b.text(0,-1.47,r"$A\subseteq B_r(c)\cup B_r(cs)$",ha="center",fontsize=11.6)
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.89,wspace=.02)
fig.savefig("figure-1.pdf",metadata={"Title":"Sunflower core and odd double-ball geometry","Creator":"OpenCombGeo"})
fig.savefig("figure-1.png",dpi=180,metadata={"Title":"Sunflower core and odd double-ball geometry"})

