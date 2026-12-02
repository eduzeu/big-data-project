"""Generate the paper's grayscale, column-width scientific figure."""
import json,os
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR','/tmp/big-data-paper-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
s=json.loads((ROOT/'completion_experiment/summary.json').read_text())
plt.rcParams.update({'font.family':'serif','font.size':8,'text.color':'black','axes.labelcolor':'black'})
fig,ax=plt.subplots(figsize=(3.36,2.3))
cs=['csv','paper','codebook','codebook_nosem']
for offset,key,label,color,hatch in [(-.19,'supported','Supported','0.35',None),(.19,'incorrect','Contradictory','white','///')]:
 values=[s['counts'][c].get(key,0) for c in cs]
 ax.bar([i+offset for i in range(4)],values,width=.37,color=color,edgecolor='black',hatch=hatch,label=label,linewidth=.7)
 for i,v in enumerate(values):ax.text(i+offset,v+.7,str(v),ha='center',fontsize=7)
ax.set_xticks(range(4),['CSV','Paper','Codebook','No semantics']);ax.tick_params(axis='x',labelsize=7)
ax.set_ylim(0,40);ax.set_ylabel('Targets out of 40');ax.legend(frameon=False,fontsize=7,loc='upper left');ax.spines[['top','right']].set_visible(False)
fig.tight_layout(pad=.6);out=ROOT/'report/figures';out.mkdir(exist_ok=True)
fig.savefig(out/'local_targets.png',dpi=400);fig.savefig(out/'local_targets.svg');plt.close(fig)

svg=out/'local_targets.svg'
svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
