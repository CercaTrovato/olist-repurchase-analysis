from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
C=Path(__file__).resolve().parent
F=C/'figures';F.mkdir(exist_ok=True)
pr=pd.read_csv(C/'data/F09-probability-diagnostics.csv')
q=pd.read_csv(C/'data/T-R6-02-value-comparison.csv')
plt.rcParams.update({'font.family':'Times New Roman','font.size':11,'axes.labelsize':11,'xtick.labelsize':11,'ytick.labelsize':11,'legend.fontsize':11,'svg.fonttype':'none','pdf.fonttype':42,'svg.hashsalt':'IS6400-role06-20261201','axes.spines.top':False,'axes.spines.right':False})
def export(fig,name):
 fig.savefig(F/(name+'.pdf'),metadata={'CreationDate':None,'ModDate':None});fig.savefig(F/(name+'.svg'),metadata={'Date':None});fig.savefig(F/(name+'.png'),dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(160/25.4,76/25.4));fig.subplots_adjust(left=.15,right=.98,top=.94,bottom=.29)
ax.bar(range(3),pr.mean_p*100,width=.53,color=['#315c85','#7c8793','#287e82']);ax.set_xticks(range(3),['Weighted LR','Ordinary LR','Native\nCatBoost']);ax.set_ylim(0,1.45);ax.set_yticks([0,.4,.8,1.2]);ax.set_ylabel('Mean predicted probability (%)');rate=230/29368*100
ax.axhline(rate,color='#a06035',ls='--',lw=1.2,label=f'Observed rate: {rate:.3f}%');ax.legend(loc='upper left',frameon=False);ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
for i,x in enumerate(pr.mean_p*100):ax.text(i,x+.025,f'{x:.3f}%',ha='center',va='bottom')
export(fig,'F09-calibration-mean')
fig,axs=plt.subplots(2,1,figsize=(160/25.4,108/25.4));fig.subplots_adjust(left=.245,right=.965,bottom=.14,top=.96,hspace=.60)
labels=['Probability','Historical pFM','Expected amount'];colors=['#315c85','#80618f','#b36736']
for ax,col,axislabel in [(axs[0],'hits','Observed repeat buyers'),(axs[1],'captured_G','Observed merchandise amount (BRL)')]:
 values=q[col].to_numpy();ax.barh(range(3),values,color=colors,height=.56);ax.set_yticks(range(3),labels);ax.invert_yaxis();ax.set_xlabel(axislabel);ax.set_xlim(0,52 if col=='hits' else 7600);ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
 for i,x in enumerate(values):ax.text(x+(0.6 if col=='hits' else 90),i,str(int(x)) if col=='hits' else f'{x:,.2f}',va='center',ha='left')
export(fig,'F10-value-tradeoff')
