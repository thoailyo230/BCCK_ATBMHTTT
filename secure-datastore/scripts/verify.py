import csv
import json
import hashlib
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]
m = json.loads((root / 'data/manifest.json').read_text(encoding='utf-8'))
for f in m['files']:
    assert hashlib.sha256((root / f['path']).read_bytes()).hexdigest() == f['sha256'], f['path']
print('Data checksum: OK')
for name in ('original', 'node22'):
    folder = root / 'results' / name
    with (folder / 'raw.csv').open(newline='', encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
    gas = [r for r in rows if r['gas']]
    blocked = [r for r in rows if r['blocked'] != '']
    assert len(gas) == 264 and len(blocked) == 24
    assert Counter(r['mode'] for r in gas) == dict.fromkeys(('V0','V1','V1-IPFS','V2'),66)
    for r in blocked:
        assert int(r['blocked']) == (0 if r['mode'] == 'V0' else 1)
    assert all(r['revoked_managed'] == '1' for r in gas if r['mode'] == 'V2')
    print(name, '264 measurements, 24 access tests, 66 managed revocations')
    with (folder / 'summary.csv').open(newline='', encoding='utf-8-sig') as f:
        assert len(list(csv.DictReader(f))) == 88
    with (folder / 'paper_comparison.csv').open(newline='', encoding='utf-8-sig') as f:
        assert len(list(csv.DictReader(f))) == 15
print('Saved result structure: OK')
