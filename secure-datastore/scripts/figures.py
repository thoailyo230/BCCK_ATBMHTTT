import csv
import json
import statistics as st
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
folder = root / 'results/original'
out = root / 'figures'
out.mkdir(exist_ok=True)
with (folder / 'raw.csv').open(newline='', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
data = [r for r in rows if r['gas']]
modes = ['V0', 'V1', 'V1-IPFS', 'V2']
shades = ['#dddddd', '#aaaaaa', '#666666', '#222222']
patterns = ['', '//', '..', 'xx']
styles = ['-', '--', '-.', ':']
marks = ['o', 's', '^', 'D']

def select(mode, **filters):
    return [r for r in data if r['mode'] == mode and all(r[k] == str(v) for k, v in filters.items())]

def mean(mode, key, **filters):
    return st.mean(float(r[key]) for r in select(mode, **filters))

def fig():
    return plt.subplots(figsize=(8, 4.5), layout='constrained')

def finish(f, a, name):
    a.spines[['top', 'right']].set_visible(False)
    a.grid(axis='y', color='#dddddd', linewidth=.5)
    a.set_axisbelow(True)
    f.savefig(out / name, dpi=160)
    plt.close(f)

def bars(a, labels, values):
    b = a.bar(labels, values, color=shades[:len(values)], edgecolor='black', linewidth=.8)
    for rect, h in zip(b, patterns):
        rect.set_hatch(h)
    return b

f,a=fig()
v=[mean(m,'gas') for m in modes]
b=bars(a,modes,v)
a.bar_label(b,labels=[f'{x:,.0f}' for x in v],padding=3)
a.set_ylim(0,max(v)*1.18);a.set_ylabel('Gas');a.set_title('Gas trung bình (66 lượt mỗi chế độ)')
finish(f,a,'01_gas_mean.png')

f,a=fig()
sizes=sorted({int(r['size']) for r in data})
for m,ls,mk in zip(modes,styles,marks):
    a.plot(sizes,[mean(m,'gas',tag_mode='same',size=s) for s in sizes],color='black',linestyle=ls,marker=mk,markersize=4,label=m)
a.set_xlabel('Kích thước payload (byte)');a.set_ylabel('Gas');a.legend(frameon=False);a.set_title('Gas theo kích thước (cùng tag)')
finish(f,a,'02_gas_size.png')

f,a=fig()
x=list(range(4))
for key,offset,color,hatch,label in [('write_ms',-.19,'#dddddd','//','Ghi'),('read_ms',.19,'#555555','..','Đọc')]:
    a.bar([i+offset for i in x],[mean(m,key) for m in modes],width=.36,color=color,edgecolor='black',hatch=hatch,label=label)
a.set_xticks(x,modes);a.set_ylabel('ms');a.legend(frameon=False);a.set_title('Độ trễ trung bình')
finish(f,a,'03_latency.png')

with (folder/'paper_comparison.csv').open(newline='',encoding='utf-8-sig') as p:
    paper=list(csv.DictReader(p))
f,a=fig()
cases=['case1','case2','case3','case4']
for key,offset,color,hatch,label in [('paper_gas',-.19,'#dddddd','//','Bài báo'),('measured_gas',.19,'#555555','..','Nguyên mẫu')]:
    a.bar([i+offset for i in x],[st.mean(float(r[key]) for r in paper if r['case']==c) for c in cases],width=.36,color=color,edgecolor='black',hatch=hatch,label=label)
a.set_xticks(x,['Case 1','Case 2','Case 3','Case 4']);a.set_ylabel('Gas');a.legend(frameon=False);a.set_title('Đối chiếu Table 1 – 4 mẫu Genome')
finish(f,a,'04_paper.png')

cov=next(iter(json.loads((folder/'coverage.json').read_text()).values()))
f,a=fig()
v=[100*sum(x>0 for x in cov['s'].values())/len(cov['s']),100*sum(x>0 for y in cov['b'].values() for x in y)/sum(len(y) for y in cov['b'].values()),100*sum(x>0 for x in cov['f'].values())/len(cov['f']),100*sum(x>0 for x in cov['l'].values())/len(cov['l'])]
b=bars(a,['Statement','Branch','Function','Line'],v)
a.bar_label(b,labels=[f'{x:.0f}%' for x in v],padding=3);a.set_ylim(0,115);a.set_ylabel('%');a.set_title('Độ bao phủ kiểm thử')
finish(f,a,'05_coverage.png')

f,a=fig()
seeds=[11,22,33]
for m,ls,mk in zip(modes,styles,marks):
    a.plot(seeds,[mean(m,'write_ms',seed=s) for s in seeds],color='black',linestyle=ls,marker=mk,label=m)
a.set_xticks(seeds);a.set_xlabel('Seed');a.set_ylabel('ms');a.legend(frameon=False);a.set_title('Độ trễ ghi trung bình theo seed')
finish(f,a,'06_seed.png')

f,a=fig()
counts=[sum(int(r['blocked']) for r in rows if r['mode']==m and r['blocked']!='') for m in modes]
b=bars(a,modes,[100*x/6 for x in counts])
a.bar_label(b,labels=[f'{x}/6' for x in counts],padding=3);a.set_ylim(0,115);a.set_ylabel('%');a.set_title('Tỷ lệ ngăn ghi trái phép')
finish(f,a,'07_prevention.png')
