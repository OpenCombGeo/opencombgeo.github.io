#!/usr/bin/env python3
"""Schematic of three matching blocks forming a binary collision conflict."""
import os
os.environ.setdefault("SOURCE_DATE_EPOCH", "1798675200")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from datetime import datetime, timezone

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,
                    "mathtext.fontset":"dejavusans","pdf.fonttype":42})
fig, ax = plt.subplots(figsize=(6.1,3.8))
ax.set_xlim(-1.3, 4.25)
ax.set_ylim(-0.75, 3.0)
ax.axis("off")
blue = "#245a81"
gold = "#8b5a21"
for i in range(3):
    y = 2-i
    ax.add_patch(FancyBboxPatch((-0.38,y-0.28),2.76,0.56,
        boxstyle="round,pad=0.03,rounding_size=0.14",
        edgecolor=blue, facecolor="#eaf3fa", linewidth=1.5, zorder=1))
    ax.text(-0.65,y,rf"$B_{i+1}$",ha="right",va="center",color=blue)
    for j,c in enumerate(("x","y","z")):
        ax.text(j,y,rf"${c}_{i+1}$",ha="center",va="center",zorder=3,
                bbox=dict(boxstyle="round,pad=0.09",fc="#eaf3fa",ec="none"))
for j,label in enumerate((r"$X$",r"$Y$",r"$Z$")):
    ax.plot([j,j],[-0.22,2.38],linestyle=(0,(3,3)),color=gold,
            linewidth=1.2,zorder=2)
    ax.text(j,2.65,label,ha="center",va="center",color=gold)
ax.text(2.6,2.0,r"$x_1+y_1=z_1$",ha="left",va="center",fontsize=10,color=blue)
ax.text(2.6,1.0,r"$x_2+y_2=z_2$",ha="left",va="center",fontsize=10,color=blue)
ax.text(2.6,0.0,r"$x_3+y_3=z_3$",ha="left",va="center",fontsize=10,color=blue)
ax.text(1,-0.47,r"Each column also sums to zero over $\mathbb{F}_2$.",
        ha="center",va="center",fontsize=10,color=gold)
fig.subplots_adjust(left=.04,right=.98,bottom=.06,top=.96)
stamp=datetime.fromtimestamp(int(os.environ["SOURCE_DATE_EPOCH"]),timezone.utc)
fig.savefig("figure-1.pdf",metadata={"Title":"Binary collision conflict",
            "Author":"OpenCombGeo","CreationDate":stamp,"ModDate":stamp})
fig.savefig("figure-1.png",dpi=180,metadata={"Software":"OpenCombGeo"})
plt.close(fig)
