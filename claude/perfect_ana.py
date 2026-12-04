import re, ast, collections
class sympy:
    @staticmethod
    def primefactors(n):
        r=[];d=2
        while d*d<=n:
            if n%d==0:
                r.append(d)
                while n%d==0: n//=d
            d+=1
        if n>1: r.append(n)
        return r
def parse(s): return [tuple(x) for x in ast.literal_eval(s)]
S={}; G=[]
for line in open('stats3.txt'):
    t=line.split(' ',3)
    if t[0]=='S':
        n=int(t[1]); name,st=t[2],t[3]
        S.setdefault(n,[]).append((name,collections.Counter()))
        for o,c in parse(st): S[n][-1][1][o]+=c
    elif t[0]=='G':
        rest=line.split(' ',4); n=int(rest[1]); i=int(rest[2]); simple=rest[3]=='true'
        c=collections.Counter()
        for o,k in parse(rest[4]): c[o]+=k
        G.append((n,i,simple,c))
def maxflow(cg,cs):
    # source->order a (cap cg[a]) -> order b with a|b (inf) -> sink (cap cs[b])
    A=list(cg); B=list(cs); N=2+len(A)+len(B); s,t=0,N-1
    cap=collections.defaultdict(int); adj=collections.defaultdict(set)
    def add(u,v,c): cap[(u,v)]+=c; adj[u].add(v); adj[v].add(u)
    for i,a in enumerate(A): add(s,1+i,cg[a])
    for j,b in enumerate(B): add(1+len(A)+j,t,cs[b])
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            if b%a==0: add(1+i,1+len(A)+j,10**18)
    f=0
    while True:
        par={s:None}; q=[s]
        for u in q:
            for v in adj[u]:
                if v not in par and cap[(u,v)]>0: par[v]=u; q.append(v)
        if t not in par: return f
        v=t; m=10**19
        while par[v] is not None: m=min(m,cap[(par[v],v)]); v=par[v]
        v=t
        while par[v] is not None: u=par[v]; cap[(u,v)]-=m; cap[(v,u)]+=m; v=u
        f+=m
# condition (A): for every prime r | n: M_r(S)/n < 1-1/r
print("== condition (A) per simple group ==")
failA=[]
for n,lst in sorted(S.items()):
    for name,cs in lst:
        bad=[r for r in sympy.primefactors(n) if sum(c for o,c in cs.items() if o%r==0)*r >= n*(r-1)]
        if bad: failA.append((name,n,bad))
print("fails (A):",failA)
print("== perfect non-simple G with a bijection to some simple S of same order ==")
cnt=0;hits=[]
for n,i,simple,cg in G:
    for name,cs in S.get(n,[]):
        f=maxflow(cg,cs)
        if not simple: cnt+=1
        if f==n and not simple: hits.append((n,i,name))
        if f==n and simple: pass
print("nonsimple perfect (G,S) pairs checked:",cnt,"hits:",hits)
# positive control: each simple G maps to its own S
print("simple G with bijection:",sum(1 for n,i,s,cg in G if s and any(maxflow(cg,cs)==n for _,cs in S[n])), "of", sum(1 for x in G if x[2]))
