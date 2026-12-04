# Claude 独立検算：S = Sp(2n,2^f)（n>=3、(n,f)!=(3,1)）。
# (1) 2|K 枝の標数 2 の T：e_max*m = 2nf、N/e_max = n/2 - c（c>=1 整数）、T の次数がすべて S の次数を割る、を満たす族で
#     次数 2(n-1)f の素数（r'）を T が持つものがあるか（Gemini 4.2 の「鍵となる主張」）。
# (2) ケース D（奇標数 Lie 型）：ell(T)<=B を使わない甘めの条件で生き残りを数える（omegaplus_even_caseD_check.py と同じ作り）。
import math
src=open('omega_step4_filter.py',encoding='utf-8').read().split('bad=0')[0]; ns={}; exec(src,ns); fam2=ns['fam']
src=open('omegaplus_even_caseD_check.py',encoding='utf-8').read().split('pairs=')[0]; exec(src)
def SE(n,f): return sorted({d*f for i in range(1,n+1) for d in range(1,2*i+1) if (2*i)%d==0})
def keyclaim(n,f):
    se=SE(n,f); bad=[]
    names=[('A',l) for l in range(1,40)]+[('2A',l) for l in range(2,40)]+[('B',l) for l in range(2,30)]+[('D',l) for l in range(4,30)]+[('2D',l) for l in range(4,30)]+[(x,0) for x in ('G2','3D4','F4','E6','2E6','E7','E8')]
    for name,l in names:
        E,N,F=fam2(name,l); em=max(E)
        if (2*n*f)%em: continue
        m=2*n*f//em
        if N*m > n*(n-2)*f: continue   # c>=1  <=>  N m <= n(n-2)f
        if (n*n*f - N*m) % (2*n*f): continue
        D=[e*m for e in E if e*m>1]
        if not all(any(s%d==0 for s in se) for d in D if d!=6): continue
        if 2*(n-1)*f in D: bad.append((name,l,m))
    return bad
def ordSp(n,f):
    q=2**f; o=q**(n*n)
    for i in range(1,n+1): o*=q**(2*i)-1
    return o
def caseD(n,f):
    S=ordSp(n,f); fs=factorint(S); q=2**f
    B=n*(n-2)*f if n%2==0 else n*(n-1)*f
    RA=[r for r in fs if r>2 and mult_order(r,2)==2*n*f]
    RB=[r for r in fs if r>2 and mult_order(r,2)==(3 if (n,f)==(3,2) else n*f)] if n%2 else None
    plus=set(primefactors(q**n+1)) if n%2==0 else set()
    surv=[]
    for p in fs:
        if p==2: continue
        for a in range(1,fs[p]+1):
            for name,o,out in fams(p**a,p,a):
                if o<=1 or S%o or v(2,o)>B: continue
                if not any(o%r==0 for r in RA): continue
                if RB is not None and not any(o%r==0 for r in RB): continue
                excl={2,p}|plus|({3} if f==1 else set())
                need=1
                for r,e in fs.items():
                    if r not in excl: need*=r**e
                if (o*out)%need: continue
                surv.append((name,p**a))
    return surv
kc=[(n,f,keyclaim(n,f)) for n in range(3,21) for f in range(1,9) if (n,f)!=(3,1)]
print('鍵となる主張の反例:',[x for x in kc if x[2]])
small=[(3,f) for f in range(2,9)]+[(4,f) for f in range(1,7)]+[(5,f) for f in range(1,4)]+[(6,f) for f in range(1,5)]+[(n,1) for n in (7,8,9,10,12)]
tot=0
for n,f in small:
    s=caseD(n,f)
    if s: print((n,f),s); tot+=1
print('ケース D 生き残り',tot,'件 /',len(small),'組')
