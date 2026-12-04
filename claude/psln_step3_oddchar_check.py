# Step 3C check for PSL(n,2^f): odd-char Lie type T (not A1, not 2G2) with v2(|T|)+v2(|Out T|) >= 10
# and log2|T| < 2.4*(v2(|T|)+v2(|Out T|))  -> print as violators (must be none, apart from those killed otherwise)
from math import gcd, log2
def v2(x):
    c=0
    while x%2==0: x//=2; c+=1
    return c
def ppow(lim):
    P=[p for p in range(3,lim) if all(p%k for k in range(2,int(p**.5)+1))]
    out=[]
    for p in P:
        a=1
        while p**a<lim: out.append((p,a,p**a)); a+=1
    return sorted(out,key=lambda t:t[2])
def P(q,L): 
    r=1
    for i in L: r*=(q**i-1)
    return r
def groups(p,a,q,R):
    for m in range(3,R+2):
        d=gcd(m,q-1); yield (f"A{m-1}",q**(m*(m-1)//2)*P(q,range(2,m+1))//d, 2*d*a)
        d=gcd(m,q+1); o=q**(m*(m-1)//2)
        for i in range(2,m+1): o*=(q**i-(-1)**i)
        yield (f"2A{m-1}",o//d,2*d*a)
    for l in range(2,R+1):
        yield (f"C{l}",q**(l*l)*P(q,[2*i for i in range(1,l+1)])//2, 2*a)
    for l in range(4,R+1):
        b=P(q,[2*i for i in range(1,l)])*q**(l*(l-1))
        d=gcd(4,q**l-1); yield (f"D{l}",b*(q**l-1)//d,(24 if l==4 else 2*d)*a)
        d=gcd(4,q**l+1); yield (f"2D{l}",b*(q**l+1)//d,2*d*a)
    yield ("G2",q**6*(q**6-1)*(q**2-1),2*a)
    yield ("3D4",q**12*(q**8+q**4+1)*(q**6-1)*(q**2-1),3*a)
    yield ("F4",q**24*P(q,[12,8,6,2]),a)
    d=gcd(3,q-1); yield ("E6",q**36*P(q,[12,9,8,6,5,2])//d,2*d*a)
    d=gcd(3,q+1); yield ("2E6",q**36*(q**12-1)*(q**9+1)*(q**8-1)*(q**6-1)*(q**5+1)*(q**2-1)//d,2*d*a)
    yield ("E7",q**63*P(q,[2,6,8,10,12,14,18])//2,2*a)
    yield ("E8",q**120*P(q,[2,8,12,14,18,20,24,30]),a)
bad=[]
for p,a,q in ppow(400):
    for name,o,out in groups(p,a,q,14):
        v=v2(o)+v2(out)
        if v>=10 and log2(o) < 2.4*v: bad.append((name,q,v,round(log2(o),2)))
print("violators:",bad)
