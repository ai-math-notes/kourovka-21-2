# Claude 独立フィルタ：S = Omega^-(2n,2^f)（n>=4）と Omega^+(2n,2^f)（n>=5 奇）の Step 4。
# 標数 2 の Lie 型 T = X(2^m) で、(a) T の原始素数の次数 e*m がすべて S のどれかの次数を割る（Zsigmondy 例外 6 は除外して甘めに）、
# (b) v2(|T|)+v2(Out) >= v2(|S|) かつ v2(|T|) <= v2(|S|)、(c) |T| <= |S|、(d) r_a, r_b の次数が T の次数 e*m のどれかを割る、を全部満たすものを列挙。
from fractions import Fraction
from math import log2
def degs_A(l): return list(range(2,l+2)), l*(l+1)//2, [(1,i) for i in range(2,l+2)]
def uni(j): return 2*j if j%2 else (j if j%4==0 else j//2)
def fam(name,l):
    # returns (E: list of primitive degrees, N, logorder_factors as list of (sign,j) for q^j - sign)
    if name=='A': E=list(range(2,l+2)); N=l*(l+1)//2; F=[(1,j) for j in range(2,l+2)]
    elif name=='2A': E=[uni(j) for j in range(2,l+2)]; N=l*(l+1)//2; F=[((-1)**j,j) for j in range(2,l+2)]
    elif name=='B': E=[d for i in range(1,l+1) for d in (i,2*i)]; N=l*l; F=[(1,2*i) for i in range(1,l+1)]
    elif name=='D': E=[d for i in range(1,l) for d in (i,2*i)]+[l]; N=l*(l-1); F=[(1,2*i) for i in range(1,l)]+[(1,l)]
    elif name=='2D': E=[d for i in range(1,l) for d in (i,2*i)]+[2*l]; N=l*(l-1); F=[(1,2*i) for i in range(1,l)]+[(-1,l)]
    elif name=='G2': E=[1,2,3,6]; N=6; F=[(1,2),(1,6)]
    elif name=='3D4': E=[1,2,3,6,12]; N=12; F=[(1,2),(1,6),(1,8),(-1,4)]  # approx
    elif name=='F4': E=[1,2,3,4,6,8,12]; N=24; F=[(1,2),(1,6),(1,8),(1,12)]
    elif name=='E6': E=[1,2,3,4,5,6,8,9,12]; N=36; F=[(1,j) for j in (2,5,6,8,9,12)]
    elif name=='2E6': E=[1,2,3,4,6,8,10,12,18]; N=36; F=[(1,2),(-1,5),(1,6),(1,8),(-1,9),(1,12)]
    elif name=='E7': E=[1,2,3,4,5,6,7,8,9,10,12,14,18]; N=63; F=[(1,j) for j in (2,6,8,10,12,14,18)]
    elif name=='E8': E=[1,2,3,4,5,6,7,8,9,10,12,14,15,18,20,24,30]; N=120; F=[(1,j) for j in (2,8,12,14,18,20,24,30)]
    return sorted(set(E)),N,F
def logord(N,F,m): return N*m+sum(j*m+log2(1-s*2.0**(-j*m)) for s,j in F)
def S_data(kind,n,f):
    if kind=='-': name,l='2D',n
    else: name,l='D',n
    E,N,F=fam(name,l); return [e*f for e in E],N*f,logord(N,F,f)
def run(kind,n,f):
    SE,v2S,lS=S_data(kind,n,f)
    if kind=='-': ea=2*n*f; eb=(2*(n-1)*f if (n,f)!=(4,1) else 3)
    else: ea=2*(n-1)*f; eb=n*f
    surv=[]
    names=[('A',l) for l in range(1,40)]+[('2A',l) for l in range(2,40)]+[('B',l) for l in range(2,30)]+[('D',l) for l in range(4,30)]+[('2D',l) for l in range(4,30)]+[(x,0) for x in ('G2','3D4','F4','E6','2E6','E7','E8')]
    for name,l in names:
        E,N,F=fam(name,l)
        for m in range(1,4*n*f+1):
            if N*m>v2S: break
            out2=1+(m&-m).bit_length()-1
            if N*m+out2<v2S: continue
            degs=[e*m for e in E if e*m!=6 and e*m>1]
            if not all(any(se%d==0 for se in SE) for d in degs): continue
            if not any(d%ea==0 for d in [e*m for e in E]): continue
            if not any(d%eb==0 for d in [e*m for e in E]): continue
            if logord(N,F,m)>lS+1e-9: continue
            surv.append((name,l,m))
    return surv
bad=0
for n in range(4,17):
    for f in range(1,9):
        s=run('-',n,f)
        if s!=[('2D',n,f)]: print('minus',n,f,s); bad+=1
for n in range(5,18,2):
    for f in range(1,9):
        s=run('+',n,f)
        if s!=[('D',n,f)]: print('plus',n,f,s); bad+=1
print('外れ',bad)
