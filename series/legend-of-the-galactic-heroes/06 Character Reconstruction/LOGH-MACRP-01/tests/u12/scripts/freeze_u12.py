"""Record the U12 freeze and release the sealed files (LOGH-MACRP-01, U12).

Usage: python -I freeze_u12.py <repository checkout> <freeze head>
Checks that the checkout is at the freeze head and that the drafts in it equal the blobs at that head, records
every draft's SHA-256 and blob id, re-hashes every sealed file (the five files of each half and the designers'
helper files) against the digests recorded at the seal (run record Section 10, tranche 14), and only then copies
the five files of each half to the administration folder. Run once, after the tranche that records U11 (tranche 15)
has passed its audit.
"""
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U12 = os.path.join(SP, 'u12')
REPO, HEAD = sys.argv[1], sys.argv[2]
RUN = 'series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01'
SEAL = json.load(open(os.path.join(U12, 'macrp_work', 'u12_seal.json'), encoding='utf-8'))
FOLDERS = {'U12-1': 'macrp_sealed_u12_1', 'U12-2': 'macrp_sealed_u12_2'}
os.makedirs(os.path.join(U12, 'macrp_admin'), exist_ok=True)


def git(*a, binary=False):
    r = subprocess.run(['git', '-C', REPO, *a], capture_output=True, check=True)
    return r.stdout if binary else r.stdout.decode('utf-8')


assert git('rev-parse', 'HEAD').strip() == HEAD, 'checkout is not at the freeze head'
assert git('status', '--porcelain', '--', RUN + '/drafts').strip() == '', 'drafts differ from the freeze head'
out = [datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       f'freeze head {HEAD} (tranche 15: U11 dispositions and draft 0.6)',
       '--- every draft model (Reinhard, Kircheis, Hilda and Oberstein at draft 0.6, and every other draft a probe may name)']
tree = {}
for ln in git('ls-tree', HEAD, RUN + '/drafts/models/').splitlines():
    meta, path = ln.split('\t')
    tree[os.path.basename(path)] = meta.split()[2]
for fn in sorted(tree):
    b = git('show', f'{HEAD}:{RUN}/drafts/models/{fn}', binary=True)
    w = open(os.path.join(REPO, RUN, 'drafts', 'models', fn), 'rb').read()
    assert b == w, fn
    out.append(f'{hashlib.sha256(b).hexdigest()}  {tree[fn]}  {fn}')
out.append('--- derived drafts')
for fn in ('LOGH_MACRP_01_DISCRIMINATION_MATRIX.md', 'LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md',
           'LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md'):
    b = git('show', f'{HEAD}:{RUN}/drafts/{fn}', binary=True)
    w = open(os.path.join(REPO, RUN, 'drafts', fn), 'rb').read()
    assert b == w, fn
    out.append(f'{hashlib.sha256(b).hexdigest()}  {fn}')
out.append('--- sealed digests at release (compare with run record Section 10, tranche 14)')
ok = True
release = []
for s in SEAL['sets']:
    folder = FOLDERS[s['set']]
    for f in s['files']:
        p = os.path.join(SP, folder, *f['file'].split('/'))
        b = open(p, 'rb').read()
        d = hashlib.sha256(b).hexdigest()
        match = d == f['sha256'] and len(b) == f['bytes']
        ok &= match
        out.append(f'{d} *{folder}/{f["file"]}  {len(b)} bytes  {"match" if match else "MISMATCH"}')
        if '/' not in f['file']:
            release.append((folder, f['file']))
assert ok, 'a sealed digest does not match: stop'
assert len(release) == 10, release
for folder, name in release:
    shutil.copyfile(os.path.join(SP, folder, name), os.path.join(U12, 'macrp_admin', name))
out.append('--- released: the ten sealed files copied to <scratchpad>/u12/macrp_admin/ after the checks above '
           '(the designers\' helper files are checked but not released)')
open(os.path.join(U12, 'macrp_work', 'freeze_and_release.txt'), 'w', encoding='utf-8', newline='\n').write(
    '\n'.join(out) + '\n')
print('\n'.join(out[:3]))
print('models', len(tree), 'sealed ok', ok, 'released', len(release))
