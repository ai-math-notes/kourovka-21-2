from sympy import isprime, primerange, primepi
from math import factorial as F
def v(r,x):
    c=0
    while x%r==0: x//=r; c+=1
    return c
spor={'M11':7920,'M12':95040,'J1':175560,'M22':443520,'J2':604800,'M23':10200960,'HS':44352000,'J3':50232960,'M24':244823040,'McL':898128000,'He':4030387200,'Ru':145926144000,'Suz':448345497600,'ON':460815505920,'Co3':495766656000,'Co2':42305421312000,'Fi22':64561751654400,'HN':273030912000000,'Ly':51765179004000000,'Th':90745943887872000,'Fi23':4089470473293004800,'Co1':4157776806543360000,'J4':86775571046077562880,"Fi24'":1255205709190661721292800,'B':4154781481226426191177580544000000,'M':808017424794512875886459904961710757005754368000000000}
bad=[]
for n in range(13,400):
    ps=[p for p in (n-2,n-3,n-4) if isprime(p)]
    if not ps or n==16: continue
    p=ps[0]; k=n-p; G=F(n)//2
    s2=bin(n).count('1'); pairs=primepi(n)-primepi(n//2)
    vb=k-s2
    r2ok = vb<=1 or (vb==2 and pairs>=4)
    lb=F(n)//((p-1)*F(k))  # |T| >= lb (integer floor ok as lower)
    lie=max(r**(3*v(r,G)) for r in primerange(2,n+1))
    lieok = lb>lie
    sp=[s for s,o in spor.items() if G%o==0 and o>=lb]
    q=max(primerange(2,n+1))
    amok=all(F(n)//(2*F(m)) > F(k)//2 or (F(n)%(2*F(m))!=0 and F(n)//F(m) > F(k)) for m in range(q,n))
    # exact: |R| = |G|/|Gbar|, |Gbar| in {m!/2, m!}; need |R| > |K_G|max
    amok=all(min(x for x in (G//(F(m)//2), G//F(m)) if True) > F(k)//2 for m in range(q,n))
    if not (r2ok and lieok and not sp and amok): bad.append((n,p,vb,pairs,lieok,sp,amok))
print(bad)
