# Simple groups of Lie type T with |T| dividing |S| and p | |T|, for S = PSL(6,2) (p=31) and PSL(7,2) (p=127).
# (Alternating A_m would need m >= p, bringing in 11, 13, ...; no sporadic group has order dividing |S| with p | order.)
from math import gcd
def P(q,L):
    r=1
    for i in L: r*=(q**i-1)
    return r
def groups(q,R):
    yield ("A1",q*(q*q-1)//gcd(2,q-1))
    for m in range(3,R+2):
        yield (f"A{m-1}",q**(m*(m-1)//2)*P(q,range(2,m+1))//gcd(m,q-1))
        o=q**(m*(m-1)//2)
        for i in range(2,m+1): o*=(q**i-(-1)**i)
        yield (f"2A{m-1}",o//gcd(m,q+1))
    for l in range(2,R+1):
        yield (f"C{l}",q**(l*l)*P(q,[2*i for i in range(1,l+1)])//gcd(2,q-1))
        if q%2: yield (f"B{l}",q**(l*l)*P(q,[2*i for i in range(1,l+1)])//2)
    for l in range(4,R+1):
        b=P(q,[2*i for i in range(1,l)])*q**(l*(l-1))
        yield (f"D{l}",b*(q**l-1)//gcd(4,q**l-1)); yield (f"2D{l}",b*(q**l+1)//gcd(4,q**l+1))
    yield ("G2",q**6*(q**6-1)*(q**2-1)); yield ("3D4",q**12*(q**8+q**4+1)*(q**6-1)*(q**2-1))
    yield ("F4",q**24*P(q,[12,8,6,2])); yield ("E6",q**36*P(q,[12,9,8,6,5,2])//gcd(3,q-1))
    yield ("2E6",q**36*(q**12-1)*(q**9+1)*(q**8-1)*(q**6-1)*(q**5+1)*(q**2-1)//gcd(3,q+1))
    yield ("E7",q**63*P(q,[2,6,8,10,12,14,18])//gcd(2,q-1)); yield ("E8",q**120*P(q,[2,8,12,14,18,20,24,30]))
    if q%2==0 and (q.bit_length()-1)%2==1:
        yield ("2B2",q*q*(q*q+1)*(q-1)); yield ("2F4",q**12*(q**6+1)*(q**4-1)*(q**3+1)*(q-1))
    if q%3==0 and round(__import__('math').log(q,3))%2==1 and q>3:
        yield ("2G2",q**3*(q**3+1)*(q-1))
for nm,N,p in [("PSL(6,2)",2**15*3**4*5*7**2*31,31),("PSL(7,2)",2**21*3**4*5*7**2*31*127,127)]:
    found=set()
    for l in [2,3,5,7,31,127]:
        a=1
        while N%(l**a)==0:
            q=l**a
            for name,o in groups(q,8):
                if o>1 and N%o==0 and o%p==0: found.add((name,q,o))
            a+=1
    print(nm, sorted(found,key=lambda t:t[2]))
