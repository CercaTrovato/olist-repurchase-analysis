"""Rebuild the 160 mm report version of F01 from the supplied aggregate cohort data."""
import csv
from datetime import date
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

root = Path(__file__).parent
with (root/"F01-data.csv").open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
plt.rcParams.update({"font.family":"Times New Roman","font.size":10.5,"pdf.fonttype":42,"svg.fonttype":"path","svg.hashsalt":"F01-role01"})
fig = plt.figure(figsize=(160/25.4,65/25.4))
ax = fig.add_axes([.150,.265,.82,.70])
labels = ["Oct. fit","Jan. dev.","Apr. eval.","May check","Jun. check"]
blue, amber = "#315578", "#AE5A2A"
for i,(r,label) in enumerate(zip(rows,labels,strict=True)):
    start,t,end = [date.fromisoformat(r[k]) for k in ("history_start","snapshot","label_end_exclusive")]
    y=4-i
    ax.barh(y,(t-start).days,left=start,height=.55,color=blue,zorder=3)
    ax.barh(y,(end-t).days,left=t,height=.55,color=amber,zorder=3)
    ax.plot(t,y,marker="o",markersize=3.6,color="#222222",zorder=4)
ticks=[date(2017,4,1),date(2017,7,1),date(2017,10,1),date(2018,1,1),date(2018,4,1),date(2018,7,1)]
ax.set_xlim(date(2017,4,1), date(2018,9,8))
ax.set_xticks(ticks, labels=["Apr.\n2017","Jul.\n2017","Oct.\n2017","Jan.\n2018","Apr.\n2018","Jul.\n2018"])
ax.set_ylim(-.55,4.55)
ax.set_yticks(list(range(4,-1,-1)),labels=labels)
ax.grid(axis="x",color="#E0E0E0",lw=.6)
ax.tick_params(length=0,pad=5)
ax.axvline(date(2018,9,1),color="#5C5C5C",linestyle="--",lw=.8)
ax.spines[["top","left","right"]].set_visible(False)
ax.spines["bottom"].set_linewidth(.6)
fig.legend([Patch(color=blue),Patch(color=amber)],["Past six calendar months","Next 90 days"],loc="lower center",bbox_to_anchor=(.53,.01),frameon=False,ncol=2,handlelength=1.1)
fig.savefig(root/"F01-time-windows.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig(root/"F01-time-windows.svg",metadata={"Date":None})
fig.savefig(root/"F01-time-windows.png",dpi=420,metadata={"Software":"Matplotlib"})
