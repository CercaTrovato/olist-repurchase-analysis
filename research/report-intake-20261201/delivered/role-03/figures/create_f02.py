from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
data=pd.read_csv(HERE.parent/"tables"/"T-R3-02_H04_initial_screening.csv")
order=["Weighted Logistic Regression","Logistic Regression","CatBoost","Random Forest","Weighted Random Forest","Weighted CatBoost","Recency rule baseline"]
data["model_label"]=pd.Categorical(data["model_label"],categories=order,ordered=True)
data=data.sort_values("model_label",ascending=False)
colors=["#ad285b" if str(m)=="Weighted Logistic Regression" else "#c2b8bc" for m in data["model_label"]]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10})
fig,ax=plt.subplots(figsize=(9,4.9),constrained_layout=True)
fig.patch.set_facecolor("#f5f2ec"); ax.set_facecolor("#f5f2ec")
y=range(len(data)); ax.barh(list(y),data["hits"],color=colors,height=.62)
ax.set_yticks(list(y),data["model_label"].astype(str)); ax.set_xlim(0,60); ax.set_xticks(range(0,61,10))
ax.set_xlabel("Repurchasers found in the fixed Top 10% list")
ax.set_title("Initial model screening: same cohort and capacity",loc="left",pad=12,fontsize=14)
ax.grid(axis="x",color="#ded8d2",linewidth=.8); ax.set_axisbelow(True)
for i,v in enumerate(data["hits"]): ax.text(v+.7,i,str(int(v)),va="center",fontsize=11,color="#26364b")
for spine in ["top","right","left"]: ax.spines[spine].set_visible(False)
ax.spines["bottom"].set_color("#8b8582"); ax.tick_params(axis="y",length=0,colors="#625d5f"); ax.tick_params(axis="x",colors="#625d5f")
for ext in ["png","svg","pdf"]: fig.savefig(HERE/f"F02_initial_screening.{ext}",dpi=220,facecolor=fig.get_facecolor())
