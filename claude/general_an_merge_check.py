# 合体定理（review-gemini.md §3）の数値確認（Claude、独立実装）
# p = n-2 以下の最大素数, q_max = n 以下の最大素数
from math import factorial, log2
N=5000
sieve=bytearray([1])*(N+1); sieve[0]=sieve[1]=0
for i in range(2,int(N**.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
primes=[i for i in range(N+1) if sieve[i]]
def vp(n,r):
    s=0
    while n: n//=r; s+=n
    return s
def s2(n): return bin(n).count('1')
spor=[7920,95040,175560,443520,604800,10200960,44352000,50232960,244823040,898128000,
 4030387200,145926144000,448345497600,460815505920,495766656000,42305421312000,
 64561751654400,273030912000000,51765179004000000,90745943887872000,4089470473293004800,
 4157776806543360000,86775571046077562880,1255205709190661721292800,
 4154781481226426191177580544000000,
 808017424794512875886459904961710757005754368000000000]
def v2int(x):
    c=0
    while x%2==0: x//=2; c+=1
    return c
lie_fail=[];spor_fail=[];step1_fail=[];step5_fail=[];orbit_fail=[]
for n in range(13,N+1):
    p=max(q for q in primes if q<=n-2); qm=max(q for q in primes if q<=n)
    An=factorial(n)//2
    v2=vp(n,2)-1
    # (*) 下界の log2
    L=log2(factorial(n))-log2(p-1)-log2(factorial(n-p))
    # Lie 型の上界 log2
    U=3*v2
    for r in primes:
        if r>n: break
        if r==2: continue
        U=max(U,3*vp(n,r)*log2(r)+v2)
    if L<=U: lie_fail.append(n)
    if n<=200:
        for M in spor:
            if An%M==0 and log2(M)+(v2-v2int(M))>=L: spor_fail.append(n); break
    if not p>n/2+1: step1_fail.append(n)
    # 奇素数 r の主因子：v_r(n!/2) < p-1
    if any(vp(n,r)>=p-1 for r in primes if 3<=r<=n): orbit_fail.append(n)
    # Step 5：m in [qm,n] で v2(R) <= (n-m)-s2(n)+s2(m) < p-1
    if max((n-m)-s2(n)+s2(m) for m in range(qm,n+1))>=p-1: step5_fail.append(n)
print("Lie 型が消えない n:",[n for n in lie_fail if n<1000], "(>=1000:",[n for n in lie_fail if n>=1000],")")
print("散在型が消えない n (<=200):",spor_fail)
print("p>n/2+1 不成立:",step1_fail)
print("奇素数の主因子で v_r>=p-1:",orbit_fail)
print("Step5 不成立:",step5_fail)
