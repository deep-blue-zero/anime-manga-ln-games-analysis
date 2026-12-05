import re
p='PARTICIPANT_BRIEF.md';s=open(p,encoding='utf-8').read()
s=re.sub(r"Never list \(ls/dir/Glob\) the roots[^\n]*", "Never list (ls/dir/Glob) the roots `CA/02_reading/`, `CA/01_extraction/` or `CA/04_units/`; open only exact paths you were given.", s)
open(p,'w',encoding='utf-8').write(s)
