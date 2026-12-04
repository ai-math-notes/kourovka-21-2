from math import gcd, prod, factorial
N=factorial(16)//2
def P(q,ds,eps=None): # prod (q^d - eps_d)
    return prod(q**d-(eps[i] if eps else 1) for i,d in enumerate(ds))
res=[]
def add(name,o):
    if o>1 and N%o==0 and sum(o%p==0 for p in (7,11,13))>=2: res.append((name,o))
qs=[p**f for p in (2,3,5,7,11,13) for f in range(1,15) if N%(p**f)==0]
for q in qs:
  for n in range(2,10):           # A_{n-1}(q)=L_n(q)
    o=q**(n*(n-1)//2)*prod(q**i-1 for i in range(2,n+1))//gcd(n,q-1); add(f"L{n}({q})",o)
    if n>=3: o=q**(n*(n-1)//2)*prod(q**i-(-1)**i for i in range(2,n+1))//gcd(n,q+1); add(f"U{n}({q})",o)
  for n in range(2,8):            # B_n, C_n
    o=q**(n*n)*prod(q**(2*i)-1 for i in range(1,n+1))//gcd(2,q-1); add(f"S{2*n}({q})/O{2*n+1}({q})",o)
  for n in range(4,8):            # D_n, 2D_n
    base=q**(n*(n-1))*prod(q**(2*i)-1 for i in range(1,n))
    add(f"O{2*n}+({q})",base*(q**n-1)//gcd(4,q**n-1)); add(f"O{2*n}-({q})",base*(q**n+1)//gcd(4,q**n+1))
  add(f"G2({q})",q**6*(q**6-1)*(q**2-1))
  add(f"3D4({q})",q**12*(q**8+q**4+1)*(q**6-1)*(q**2-1))
  add(f"F4({q})",q**24*(q**12-1)*(q**8-1)*(q**6-1)*(q**2-1))
  add(f"E6({q})",q**36*prod(q**d-1 for d in (12,9,8,6,5,2))//gcd(3,q-1))
  add(f"2E6({q})",q**36*(q**12-1)*(q**9+1)*(q**8-1)*(q**6-1)*(q**5+1)*(q**2-1)//gcd(3,q+1))
for m in range(1,8,2):
  q=2**m; add(f"Sz({q})",q*q*(q*q+1)*(q-1)) if m>1 else None
  q=3**m; add(f"R({q})",q**3*(q**3+1)*(q-1)) if m>1 else None
  q=2**m; add(f"2F4({q})",q**12*(q**6+1)*(q**4-1)*(q**3+1)*(q-1)) if m>1 else None
for r in sorted(set(res),key=lambda x:x[1]): print(*r)
