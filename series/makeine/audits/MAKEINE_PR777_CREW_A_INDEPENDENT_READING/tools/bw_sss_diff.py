import glob,re,difflib,os
def lines(k, spines=None):
    out=[]
    for f in sorted(glob.glob(k+'/text/*.txt')):
        s=os.path.basename(f)[:4]
        if spines and s not in spines: continue
        for l in open(f,encoding='utf-8'):
            loc,_,t=l.rstrip('\n').partition('\t')
            if t.startswith('[IMG'): continue
            out.append((loc,re.sub(r'\s+','',re.sub(r'〘[^〙]*〙','',t))))
    return out
pairs={'BW-V01':['s024','s025','s026'],'BW-V02':['s036','s037','s038'],'BW-V03':['s047','s048','s049','s050'],'BW-V04':['s062','s063','s064'],'BW-V05':['s079','s080','s081'],'BW-V06':['s087','s088','s089']}
for b,sp in pairs.items():
    A=lines(b); B=lines('SSS',sp)
    sm=difflib.SequenceMatcher(None,[x[1] for x in A],[x[1] for x in B],autojunk=False)
    print('#####',b,'vs SSS',sp,'ratio=%.3f'%sm.ratio())
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': continue
        print(op)
        for x in A[i1:i2]: print('  BW ',x[0],x[1][:120])
        for x in B[j1:j2]: print('  SSS',x[0],x[1][:120])
