# Run after manually downloading/cloning the official dataset. Does not execute contracts.
import sys,pathlib,hashlib,json,subprocess,datetime
root=pathlib.Path(sys.argv[1]).resolve(); folder=root/'dataset'; assert folder.is_dir(),'Missing dataset directory'
seen={}; rows=[]
for f in sorted(folder.rglob('*.sol')):
 b=f.read_bytes(); h=hashlib.sha256(b).hexdigest(); rows.append({'path':str(f.relative_to(root)),'category':f.parent.name,'sha256':h,'bytes':len(b),'duplicate_of':seen.get(h)}); seen.setdefault(h,str(f.relative_to(root)))
try: commit=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
except Exception: commit=None
out={'source':'https://github.com/smartbugs/smartbugs-curated','manifest_created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'commit':commit,'license_note':'Check repository LICENSE and each original contract license','files':rows,'unique_exact':len(seen),'total':len(rows)}
pathlib.Path('data/smartbugs_manifest.json').write_text(json.dumps(out,indent=2),encoding='utf8');print('Total',len(rows),'exact unique',len(seen))
