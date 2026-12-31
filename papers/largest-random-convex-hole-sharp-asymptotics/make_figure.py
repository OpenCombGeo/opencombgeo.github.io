#!/usr/bin/env python3
"""Deterministic schematic for thin plates and parabola stencil cells."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
from pathlib import Path

OUT=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                     "axes.titlesize":11,"pdf.compression":9})
fig,axs=plt.subplots(1,2,figsize=(9,3.55),gridspec_kw={"width_ratios":[1,1.30]})
a,b=axs
# a planar cross-section of two plates with a localized common region.
a.add_patch(Circle((0,0),1.0,facecolor="#fbfbfa",edgecolor="#aeb7bd",lw=1.1))
for angle,offset,colour,label in [(24,0.07,"#126b85","P"),(-36,-0.05,"#a34c32","Q")]:
    t=np.deg2rad(angle)
    u=np.array([np.cos(t),np.sin(t)])
    v=np.array([-u[1],u[0]])
    centre=offset*v
    half=0.82
    width=0.13
    points=np.array([centre+su*half*u+sv*width/2*v for su,sv in [(-1,-1),(1,-1),(1,1),(-1,1)]])
    a.add_patch(Polygon(points,closed=True,facecolor=colour,edgecolor=colour,lw=1.0,alpha=.32))
    a.plot([*(centre-half*u)[:1],*(centre+half*u)[:1]],[(centre-half*u)[1],(centre+half*u)[1]],color=colour,lw=1.1)
    p=centre+.89*u
    a.text(p[0],p[1]+.06,label,ha="center",va="center",color=colour,fontweight="bold")
a.annotate("small common region",xy=(.08,.015),xytext=(-.87,-.93),
           arrowprops={"arrowstyle":"-","color":"#54616a","lw":.9},
           fontsize=9,color="#39434b",ha="left")
a.set(xlim=(-1.08,1.08),ylim=(-1.08,1.08),aspect="equal")
a.set_title("Two thin plates",pad=7)
a.axis("off")
# normalized 2D plate; curved strips about the graph rather than unrelated rectangles.
b.add_patch(Rectangle((-1.02,-.12),2.04,1.02,facecolor="#f9fafb",edgecolor="#92a3ae",lw=1.1))
def g(x):return .65*x*x+.045
xx=np.linspace(-.97,.97,500)
b.plot(xx,g(xx),color="#126b85",lw=1.15,zorder=2)
centers=np.linspace(-.87,.87,8)
h=centers[1]-centers[0]
# enlarged for visibility; all cells are actual graph neighborhoods.
err=.022
for i,x in enumerate(centers):
    t=np.linspace(x-.18*h,x+.18*h,20)
    poly=np.column_stack((np.r_[t,t[::-1]],np.r_[g(t)-err,(g(t)+err)[::-1]]))
    b.add_patch(Polygon(poly,closed=True,facecolor="#a5d7e4",edgecolor="#126b85",lw=.8,zorder=3))
    b.plot(x,g(x),"o",ms=3.0,color="#113f50",zorder=4)
# indicate one tangent supporting line through chosen point
x=centers[2]
t=np.array([x-.31,x+.31])
b.plot(t,g(x)+1.3*x*(t-x),"--",color="#a34c32",lw=.95,zorder=2)
b.text(-.92,.8,"cells near a parabola",color="#39434b",fontsize=9)
b.annotate("one point per cell",xy=(centers[5],g(centers[5])),xytext=(.15,.62),
           arrowprops={"arrowstyle":"-","color":"#54616a","lw":.8},fontsize=9,color="#39434b",ha="center")
b.set(xlim=(-1.09,1.09),ylim=(-.18,.95))
b.set_title("Normalized stencil",pad=7)
b.axis("off")
fig.subplots_adjust(left=.025,right=.975,bottom=.045,top=.89,wspace=.20)
fig.savefig(OUT/"figure-1.pdf",metadata={"Creator":"OpenCombGeo","CreationDate":None,"ModDate":None})
fig.savefig(OUT/"figure-1.png",dpi=180,metadata={"Software":"OpenCombGeo"})
plt.close(fig)
