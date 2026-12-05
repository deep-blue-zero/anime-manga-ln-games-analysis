import sys
p='CHECKPOINT.md';s=open(p,encoding='utf-8').read()
row=sys.argv[1]+'\n'
i=s.index('\nUsage log'); s=s[:i].rstrip('\n')+'\n'+row+s[i:]
open(p,'w',encoding='utf-8').write(s)
