# PSU(n,2^f), 5<=n<=12, 1<=f<=8: char-2 Lie-type T with N*m <= C(n,2)f, all Zsigmondy orders of |T| allowed by |S|,
# and both required unitary-primitive orders present: nu=j -> ord_2 = jf (j%4==0), 2jf (j odd), (j/2)f (j%4==2); ord 6 -> use r=7 (ord 3).
# (round 1 version had wrong required orders for j%4==2; corrected 2026-12-03 after Gemini's Step 1)
# extra 2-part test: N*m >= C(n,2)f - (1+v2(m)) - 1  (|T|_2*|Out T|_2 >= |S|_2, v2(Out)<=2+v2(m) generous)
from math import comb
exec(open(__file__.replace('psun_step4_filter.py','psl4_step4_check.py')).read().split('# note:')[0])
def divs(x): return {d for d in range(1,x+1) if x%d==0}
for n in range(5,13):
  for f in range(1,9):
    V=comb(n,2)*f
    gens=[j*f if j%2==0 else 2*j*f for j in range(2,n+1)]
    o=lambda j: j*f if j%4==0 else (2*j*f if j%2 else (j//2)*f)
    req=tuple(3 if o(j)==6 else o(j) for j in (n,n-1))
    surv=[]
    for name,N,E,par in fams(16):
      for m in range(1,V//N+1):
        if par=="odd" and m%2==0: continue
        v2m=(m&-m).bit_length()-1
        if N*m < V-(2+v2m): continue
        ks=set()
        for e in E: ks|=divs(e*m)
        if any(k>2 and k!=6 and not any(g%k==0 for g in gens) for k in ks): continue
        if all(any(k%r==0 for k in ks) for r in req): surv.append(f"{name}({m})")
    print((n,f),surv)
