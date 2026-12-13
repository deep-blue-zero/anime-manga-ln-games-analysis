"""Record the U9 freeze and release the sealed files (LOGH-MACRP-01, U9).

Usage: python freeze_u9.py <repository checkout> <freeze head>
Checks that the drafts in the checkout equal the blobs at the freeze head, records every draft's SHA-256 and blob id,
re-hashes the ten sealed files against the digests recorded in run record Section 10 (tranche 11), and only then copies
them to the administration folder. Run once, after the tranche that records U8 has passed its audit.
"""
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
U9 = os.path.join(SP, 'u9')
REPO, HEAD = sys.argv[1], sys.argv[2]
RUN = 'series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01'
SEAL = json.load(open(os.path.join(SP, 'u8', 'macrp_work', 'u9_seal.json'), encoding='utf-8'))
os.makedirs(os.path.join(U9, 'macrp_work'), exist_ok=True)
os.makedirs(os.path.join(U9, 'macrp_admin'), exist_ok=True)


def git(*a, binary=False):
    r = subprocess.run(['git', '-C', REPO, *a], capture_output=True, check=True)
    return r.stdout if binary else r.stdout.decode('utf-8')


assert git('rev-parse', 'HEAD').strip() == HEAD, 'checkout is not at the freeze head'
assert git('status', '--porcelain', '--', RUN + '/drafts').strip() == '', 'drafts differ from the freeze head'
out = [datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       f'freeze head {HEAD} (tranche 12: U8 dispositions and draft 0.5)',
       '--- every draft model (the 14 subjects at draft 0.5, or 0.4 for Annerose and Rubinsky, and every other draft a probe may name)']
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
    out.append(f'{hashlib.sha256(b).hexdigest()}  {fn}')
out.append('--- sealed digests at release (compare with run record Section 10, tranche 11)')
ok = True
for half, folder in (('U9-1', 'macrp_sealed_u9_1'), ('U9-2', 'macrp_sealed_u9_2')):
    for name, want, size in sorted(SEAL[half]['files']):
        p = os.path.join(SP, folder, name)
        b = open(p, 'rb').read()
        d = hashlib.sha256(b).hexdigest()
        match = d == want and len(b) == size
        ok &= match
        out.append(f'{d} *{folder}/{name}  {len(b)} bytes  {"match" if match else "MISMATCH"}')
assert ok, 'a sealed digest does not match: stop'
for half, folder in (('U9-1', 'macrp_sealed_u9_1'), ('U9-2', 'macrp_sealed_u9_2')):
    for name, _, _ in SEAL[half]['files']:
        shutil.copyfile(os.path.join(SP, folder, name), os.path.join(U9, 'macrp_admin', name))
out.append('--- released: the ten sealed files copied to <scratchpad>/u9/macrp_admin/ after the checks above')
open(os.path.join(U9, 'macrp_work', 'freeze_and_release.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('\n'.join(out[:3]))
print('models', len(tree), 'sealed ok', ok)
