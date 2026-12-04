# Claude 独立検証：PSL(3,2^f) に対し |T| | |S|, 2∤|K| の v2 条件 (v2|T| <= 4f <= v2|T|+v2|Out T|) を満たす標数2 Lie型 T を全列挙
from math import gcd
def prod(l):
    r=1
    for x in l: r*=x
    return r
def v2(n): return (n & -n).bit_length()-1
def fams(m):
    Q=2**m; out=[]
    for n in range(2,12):  # PSL(n,Q)
        o=Q**(n*(n-1)//2)*prod(Q**i-1 for i in range(2,n+1))//gcd(n,Q-1)
        if not (n==2 and m==1): out.append((f'A{n-1}({Q})',o,(2 if n>2 else 1)*m*gcd(n,Q-1)))
    for n in range(3,12):  # PSU(n,Q)
        o=Q**(n*(n-1)//2)*prod(Q**i-(-1)**i for i in range(2,n+1))//gcd(n,Q+1)
        if not (n==3 and m==1): out.append((f'2A{n-1}({Q})',o,2*m*gcd(n,Q+1)))
    for n in range(2,8):  # Sp(2n,Q)
        if n==2 and m==1: continue
        o=Q**(n*n)*prod(Q**(2*i)-1 for i in range(1,n+1)); out.append((f'C{n}({Q})',o,(2 if n==2 else 1)*m))
    for n in range(4,8):
        o=Q**(n*(n-1))*(Q**n-1)*prod(Q**(2*i)-1 for i in range(1,n)); out.append((f'D{n}({Q})',o,(6 if n==4 else 2)*m))
        o=Q**(n*(n-1))*(Q**n+1)*prod(Q**(2*i)-1 for i in range(1,n)); out.append((f'2D{n}({Q})',o,2*m))
    if m>1: out.append((f'G2({Q})',Q**6*(Q**6-1)*(Q**2-1),m))
    out.append((f'3D4({Q})',Q**12*(Q**8+Q**4+1)*(Q**6-1)*(Q**2-1),3*m))
    out.append((f'F4({Q})',Q**24*(Q**2-1)*(Q**6-1)*(Q**8-1)*(Q**12-1),2*m))
    if m%2==1 and m>1:
        out.append((f'2B2({Q})',Q**2*(Q**2+1)*(Q-1),m))
        out.append((f'2F4({Q})',Q**12*(Q**6+1)*(Q**4-1)*(Q**3+1)*(Q-1),m))
    if m==1: out.append(('2F4(2)\'',2**11*3**3*5**2*13,2))
    return out
for f in range(3,25):
    q=2**f; S=q**3*(q**2-1)*(q**3-1)//gcd(3,q-1)
    hits=[]
    for m in range(1,3*f+1):
        for name,o,outo in fams(m):
            if v2(o)>3*f: continue
            if S%o==0 and v2(o)<=3*f<=v2(o)+v2(outo): hits.append((name,S//o))
    print(f,[h for h in hits if h[1]!=1], 'self' if any(h[1]==1 for h in hits) else 'NO SELF')
