# PSU(4,2^f): char-2 Lie-type T with N*m<=6f, all Zsigmondy degrees dividing 2f/4f/6f, and both 4f,6f present
# cyclotomic degree sets (in q) and N for char-2 simple groups of Lie type
def fams(L=12):
    out=[]
    for l in range(1,L):
        out.append((f"A{l}",l*(l+1)//2,set(range(1,l+2))-{1}|{1}, None))
        E=set([1])
        for i in range(2,l+2):
            E|= {i} if i%2==0 else {2*i}
            E|= {1,2}
        if l>=2: out.append((f"2A{l}",l*(l+1)//2,E,None))
        if l>=2: out.append((f"B{l}",l*l,{1}|{2*i for i in range(1,l+1)}|{i for i in range(1,l+1)},None))
        if l>=4:
            out.append((f"D{l}",l*(l-1),{1,2,l}|{2*i for i in range(1,l)}|{i for i in range(1,l)},None))
            out.append((f"2D{l}",l*(l-1),{1,2,2*l}|{2*i for i in range(1,l)}|{i for i in range(1,l)},None))
    out+= [("2B2",2,{1,4},"odd"),("G2",6,{1,2,3,6},None),("3D4",12,{1,2,3,6,12},None),("2F4",12,{1,2,4,6,12},"odd"),
           ("F4",24,{1,2,3,4,6,8,12},None),("E6",36,{1,2,3,4,5,6,8,9,12},None),("2E6",36,{1,2,3,4,6,8,10,12,18},None),
           ("E7",63,{1,2,3,4,5,6,7,8,9,10,12,14,18},None),("E8",120,{1,2,3,4,5,6,7,8,9,10,12,14,15,18,20,24,30},None)]
    return out
# note: B_l set: |B_l(q)| has q^{2i}-1 factors -> divisors of 2i
def degs(E):
    D=set()
    for e in E: D|={d for d in range(1,e+1) if e%d==0}
    return D
for f in range(2,31):
    ok=[]
    allowed=lambda k: any((j*f)%k==0 for j in (2,4,6))
    for name,N,E,par in fams():
        for m in range(1,6*f//N+1):
            if par=="odd" and m%2==0: continue
            ks={e*m for e in degs(E)}
            ks2={k for k in ks if k not in (1,6)}
            if not all(allowed(k) for k in ks2): continue
            if not any(k%(4*f)==0 for k in ks): continue
            if not any(k%(6*f)==0 for k in ks): continue
            ok.append((name,m))
    print(f,ok)
