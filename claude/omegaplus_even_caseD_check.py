# Claude 独立検算：S = Omega^+(2n,2^f)（n 偶数）の「2 | |K| かつ T が奇標数 Lie 型」（ケース D）。
# ell(T) <= B の条件は使わず（甘め）、次を全部満たす奇標数 Lie 型 T を列挙する：
#  |T| が |S| を割る、v2(|T|) <= B=(n-2)(n-1)f、次数 2(n-1)f と (n-1)f（(4,2) は 3）の原始素数をそれぞれ 1 つ以上含む、
#  |S| の {2,3,p}'-部分（f>=2 かつ (n,f)!=(4,3) なら {2,p}'-部分）が |T|*|Out| を割る（Out は大きめ 24*a*d で甘め）。
from math import gcd
from sympy import factorint, primefactors
def ordS(n,f):
    q=2**f; o=q**(n*(n-1))*(q**n-1)
    for i in range(1,n): o*=q**(2*i)-1
    return o
def v(p,x):
    c=0
    while x%p==0: x//=p; c+=1
    return c
def mult_order(r,b):
    k,x=1,b%r
    while x!=1: x=x*b%r; k+=1
    return k
def fams(q,p,a):
    P=lambda ds,s=None: __import__('functools').reduce(lambda x,y:x*y,[q**d-(s(d) if s else 1) for d in ds],1)
    out=[]
    for l in range(1,40):
        N=l*(l+1)//2
        if q**N>10**200: break
        d=gcd(l+1,q-1); out.append((f'A{l}',q**N*P(range(2,l+2))//d,24*a*d))
        if l>=2:
            d=gcd(l+1,q+1); out.append((f'2A{l}',q**N*P(range(2,l+2),lambda i:(-1)**i)//d,24*a*d))
        if l>=2: out.append((f'BC{l}',q**(l*l)*P([2*i for i in range(1,l+1)])//2,24*a*2))
        if l>=4:
            out.append((f'D{l}',q**(l*(l-1))*(q**l-1)*P([2*i for i in range(1,l)])//gcd(4,q**l-1),24*a*8))
            out.append((f'2D{l}',q**(l*(l-1))*(q**l+1)*P([2*i for i in range(1,l)])//gcd(4,q**l+1),24*a*8))
    out.append(('G2',q**6*(q**6-1)*(q**2-1),24*a))
    if p==3 and a%2==1: out.append(('2G2',q**3*(q**3+1)*(q-1),24*a))
    out.append(('3D4',q**12*(q**8+q**4+1)*(q**6-1)*(q**2-1),24*a))
    out.append(('F4',q**24*(q**12-1)*(q**8-1)*(q**6-1)*(q**2-1),24*a))
    out.append(('E6',q**36*(q**12-1)*(q**9-1)*(q**8-1)*(q**6-1)*(q**5-1)*(q**2-1)//gcd(3,q-1),24*a*3))
    out.append(('2E6',q**36*(q**12-1)*(q**9+1)*(q**8-1)*(q**6-1)*(q**5+1)*(q**2-1)//gcd(3,q+1),24*a*3))
    out.append(('E7',q**63*P([2,6,8,10,12,14,18])//gcd(2,q-1),24*a*2))
    out.append(('E8',q**120*P([2,8,12,14,18,20,24,30]),24*a))
    return out
def check(n,f):
    S=ordS(n,f); B=(n-2)*(n-1)*f
    fs=factorint(S)
    ea=2*(n-1)*f; eb=3 if (n,f)==(4,2) else (n-1)*f
    RA=[r for r in fs if r>2 and mult_order(r,2)==ea]; RB=[r for r in fs if r>2 and mult_order(r,2)==eb]
    small3 = (f==1 or (n,f)==(4,3))
    surv=[]
    for p in fs:
        if p==2: continue
        a=1
        while p**a<=fs[p]*0+p**fs[p]:
            q=p**a
            for name,o,out in fams(q,p,a):
                if o<=1 or S%o: continue
                if v(2,o)>B: continue
                if not any(o%r==0 for r in RA) or not any(o%r==0 for r in RB): continue
                excl={2,p}|({3} if small3 else set())
                need=1
                for r,e in fs.items():
                    if r not in excl: need*=r**e
                if (o*out)%need: continue
                if name in ('A1',) and q<4: continue
                surv.append((name,q))
            a+=1
    return surv
pairs=[(4,2),(4,3),(4,4),(4,5),(6,1),(6,2),(8,1),(10,1)]
extra=[(n,f) for n in range(4,13,2) for f in range(1,7) if (n,f)!=(4,1) and (n,f) not in pairs]
tot=0
for P in pairs+extra:
    s=check(*P)
    if s: print(P,s); tot+=1
print('生き残り', tot, '件 / 調べた組', len(pairs+extra))
