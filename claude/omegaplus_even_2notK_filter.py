# Claude 独立フィルタ：S = Omega^+(2n,2^f)、n 偶数、(n,f) != (4,1) の「2 ∤ |K|」枝 Step 4。
# omega_step4_filter.py の run() を流用（r_b の次数は (n-1)f、ただし (4,2) は 7 で次数 3）。位数は桁の比較だけなので、
# 生き残りは「位数の割り算」で別に消す必要がある（F_4(2^{f/2}) が該当）。
import importlib.util,sys
spec=importlib.util.spec_from_file_location('om','omega_step4_filter.py')
src=open('omega_step4_filter.py',encoding='utf-8').read().split('bad=0')[0]
ns={}; exec(src,ns)
fam,logord,S_data=ns['fam'],ns['logord'],ns['S_data']
def run(n,f):
    SE,v2S,lS=S_data('+',n,f)
    ea=2*(n-1)*f; eb=3 if (n,f)==(4,2) else (n-1)*f
    surv=[]
    names=[('A',l) for l in range(1,40)]+[('2A',l) for l in range(2,40)]+[('B',l) for l in range(2,30)]+[('D',l) for l in range(4,30)]+[('2D',l) for l in range(4,30)]+[(x,0) for x in ('G2','3D4','F4','E6','2E6','E7','E8')]
    for name,l in names:
        E,N,F=fam(name,l)
        for m in range(1,4*n*f+1):
            if N*m>v2S: break
            if N*m+(m&-m).bit_length()<v2S: continue
            D=[e*m for e in E]
            if not all(any(se%d==0 for se in SE) for d in D if d>1 and d!=6): continue
            if not any(d%ea==0 for d in D) or not any(d%eb==0 for d in D): continue
            if logord(N,F,m)>lS+1e-9: continue
            surv.append((name,l,m))
    return surv
odd=[]
for n in range(4,17,2):
    for f in range(1,9):
        if (n,f)==(4,1): continue
        s=[x for x in run(n,f) if x!=('D',n,f)]
        if s: odd.append((n,f,s))
for x in odd: print(x)
print('S 以外の生き残り',len(odd),'件')
