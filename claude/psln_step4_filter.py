# PSL(n,2^f), 5<=n<=12, 1<=f<=8: char-2 Lie-type T with N*m <= C(n,2)f, every Zsigmondy order of |T| dividing some j*f (j<=n),
# and multiples of n*f and (n-1)*f both present. Result: only A_{n-1}(2^f)=S and 2D_n(2^{f/2}) (f even).
from math import comb
exec(open(__file__.replace('psln_step4_filter.py','psl4_step4_check.py')).read().split('# note:')[0])
def divs(x): return {d for d in range(1,x+1) if x%d==0}
for n in range(5,13):
  for f in range(1,9):
    if f==1 and n in (6,7): continue
    V=comb(n,2)*f; surv=[]
    for name,N,E,par in fams(16):
      for m in range(1,V//N+1):
        if par=="odd" and m%2==0: continue
        ks=set()
        for e in E: ks|=divs(e*m)
        if any(k>1 and k!=6 and not any((j*f)%k==0 for j in range(1,n+1)) for k in ks): continue
        if any(k%(n*f)==0 for k in ks) and any(k%((n-1)*f)==0 for k in ks): surv.append(f"{name}({m})")
    print((n,f),surv)
