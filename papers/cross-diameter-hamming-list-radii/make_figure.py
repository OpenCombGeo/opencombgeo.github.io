"""Generate Figure 1 (Python 3 and Matplotlib)."""
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
os.environ.setdefault("MPLCONFIGDIR", str(Path.cwd()/"mpl-cache"))
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
mpl.rcParams.update({"font.family":"DejaVu Sans","pdf.fonttype":42})
fig=plt.figure(figsize=(7.1,2.88))
colors={0:"#e3f2ef",0.5:"#80bbb6",1:"#17465c"}
for index,(left,active,title) in enumerate(zip([.064,.402,.74],[1,5,3],["First cut","Second cut","Mixed costs"])):
    ax=fig.add_axes([left,.05,.22,.774])
    ax.set(xlim=(0,4),ylim=(6,0))
    ax.set_title(title,pad=21,fontsize=11,weight="medium",color="#14384c")
    for j in range(4):
        ax.text(j+.5,-.35,str(j+1),ha="center",va="center",fontsize=9)
    for i in range(6):
        ax.text(-.31,i+.5,str(i+1),ha="center",va="center",fontsize=9)
        for j in range(4):
            value=0 if j==0 else 1 if j==3 else .5 if index==2 and 1<=i<5 else int(i>=active)
            ax.add_patch(Rectangle((j,i),1,1,ec="white",fc=colors[value],lw=1.2))
            ax.text(j+.5,i+.5,"½" if value==.5 else str(value),ha="center",va="center",fontsize=11,color="white" if value==1 else "#12394a")
    ax.axis("off")
for x,t in [(.314,"+"),(.672,"=")]:
    fig.text(x,.434,t,ha="center",va="center",fontsize=17)
for x in [.021,.357]:
    fig.text(x,.434,"½",ha="center",va="center",fontsize=15)
fig.savefig("figure-1.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig("figure-1.png",dpi=250)
