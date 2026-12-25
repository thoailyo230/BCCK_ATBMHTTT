import csv,statistics,collections,pathlib
p=pathlib.Path('results'); rows=list(csv.DictReader((p/'raw.csv').open())); groups=collections.defaultdict(list)
for r in rows:
 if r['gas']: groups[(r['mode'],r['tag_mode'],r['size'])].append(r)
with (p/'summary.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['mode','tag_mode','size','n','gas_mean','gas_sd','write_ms_mean','read_ms_mean']);
 for k,g in groups.items():
  a=[int(r['gas']) for r in g];w.writerow([*k,len(g),statistics.mean(a),statistics.stdev(a) if len(a)>1 else '',statistics.mean(float(r['write_ms']) for r in g),statistics.mean(float(r['read_ms']) for r in g)])
for mode in sorted({r['mode'] for r in rows}):
 a=[int(r['blocked']) for r in rows if r['mode']==mode and r['blocked']!='']; print(mode,'blocked',sum(a),'/',len(a))
