# Claude 独立検算：標数 2 の例外型 S について、2 ∤ |K| のもとで残る標数 2 の Lie 型 T を正確な位数で篩う。
# 条件：|T| が |S| を割る、v2(|T|) <= v2(|S|) <= v2(|T|)+v2(|Out T|)（Out の 2 部分は 1+v2(m) で甘め）、
#       S で 2 と非隣接な次数 d*f（表の値）の原始素数を T がすべて持つ。
from math import gcd
from functools import reduce
from sympy import cyclotomic_poly
def prod(xs): return reduce(lambda a,b:a*b, xs, 1)
def P(q,ds,sg=None): return prod([q**d-(sg(d) if sg else 1) for d in ds])
def orders(m):
    q=2**m; L=[]
    for l in range(1,25):
        L.append((f'A{l}',m,q**(l*(l+1)//2)*P(q,range(2,l+2))//gcd(l+1,q-1)))
        if l>=2: L.append((f'2A{l}',m,q**(l*(l+1)//2)*P(q,range(2,l+2),lambda i:(-1)**i)//gcd(l+1,q+1)))
        if l>=2: L.append((f'C{l}',m,q**(l*l)*P(q,[2*i for i in range(1,l+1)])))
        if l>=4:
            L.append((f'D{l}',m,q**(l*(l-1))*(q**l-1)*P(q,[2*i for i in range(1,l)])))
            L.append((f'2D{l}',m,q**(l*(l-1))*(q**l+1)*P(q,[2*i for i in range(1,l)])))
    if m>=2: L.append(('G2',m,q**6*(q**6-1)*(q**2-1)))
    L.append(('3D4',m,q**12*(q**8+q**4+1)*(q**6-1)*(q**2-1)))
    if m%2==1 and m>=3:
        L.append(('2B2',m,q**2*(q**2+1)*(q-1)))
        L.append(('2F4',m,q**12*(q**6+1)*(q**4-1)*(q**3+1)*(q-1)))
    L.append(('F4',m,q**24*P(q,[2,6,8,12])))
    L.append(('E6',m,q**36*P(q,[2,5,6,8,9,12])//gcd(3,q-1)))
    L.append(('2E6',m,q**36*(q**12-1)*(q**9+1)*(q**8-1)*(q**6-1)*(q**5+1)*(q**2-1)//gcd(3,q+1)))
    L.append(('E7',m,q**63*P(q,[2,6,8,10,12,14,18])))
    L.append(('E8',m,q**120*P(q,[2,8,12,14,18,20,24,30])))
    return L
def v2(x): return (x&-x).bit_length()-1
def hasprim(o,k):
    if k==6: return True   # Zsigmondy 例外は甘めに通す
    g=gcd(o,int(cyclotomic_poly(k,2)))
    for p in range(2,k+1):
        if k%p==0:
            while g%p==0: g//=p
    return g>1
NONADJ={'G2':[3,6],'3D4':[12],'2F4':[12],'F4':[8,12],'E6':[8,9,12],'2E6':[8,12,18],'E7':[7,9,14,18],'E8':[15,20,24,30]}
def run(Sname,f):
    S=[o for n,m,o in orders(f) if n==Sname][0]; vS=v2(S)
    out=[]
    for m in range(1,vS+1):
        for n,mm,o in orders(m):
            if o<=1 or v2(o)>vS or S%o: continue
            if v2(o)+1+v2(m)<vS: continue
            if not all(hasprim(o,d*f) for d in NONADJ[Sname]): continue
            if (n,mm)!=(Sname,f): out.append((n,mm))
    return out
bad=[]
for Sname in NONADJ:
    for f in range(1,9):
        if Sname=='G2' and f<2: continue
        if Sname=='2F4' and (f%2==0 or f<3): continue
        if Sname in ('E7','E8') and f>4: continue
        s=run(Sname,f)
        if s: bad.append((Sname,f,s))
print('S 以外の生き残り:',bad)
