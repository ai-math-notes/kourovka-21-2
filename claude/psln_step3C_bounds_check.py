# check Gemini's closed-form L < |T| and |T|_2*|Out T|_2 <= U (Step 3C, PSL(n,2^f) round 2), q' < 400 odd prime powers, ranks up to 14
import importlib.util, math, re
spec=importlib.util.spec_from_file_location("c","psln_step3_oddchar_check.py")
src=open("psln_step3_oddchar_check.py").read().split("bad=[]")[0]; exec(src)
def LU(name,q,a):
    lg=math.log2; s=0.5*lg(q)
    if re.match(r"^2?A",name):
        m=int(re.sub(r"^2?A","",name))+1; return lg(4/(5*m))+(m*m-1)*lg(q), lg(4/3)+s+(m-1)*lg(2*(q+1))
    if name[0]=="C": l=int(name[1:]); return lg(2/5)+(2*l*l+l)*lg(q), lg(2/3)+s+l*lg(q+1)+(2*l-1)
    if re.match(r"^2?D",name): l=int(re.sub(r"^2?D","",name)); return (2*l*l-l)*lg(q)-lg(6), lg(4/3)+s+lg(l)+l*lg(q+1)+(2*l-3)
    t={"G2":(4/5,14,16/3,2),"3D4":(4/5,28,8/3,2),"F4":(4/5,52,256/3,4),"E6":(1/4,78,512/3,6),"2E6":(1/4,78,512/3,6),"E7":(2/5,133,2048/3,7),"E8":(4/5,248,32768/3,8)}[name]
    return lg(t[0])+t[1]*lg(q), lg(t[2])+s+t[3]*lg(q+1)
bad=[]
for p,a,q in ppow(400):
    for name,o,out in groups(p,a,q,14):
        L,U=LU(name,q,a)
        if not (L<math.log2(o)): bad.append(("L",name,q))
        if not (v2(o)+v2(out)<=U+1e-9): bad.append(("U",name,q,v2(o)+v2(out),round(U,2)))
print("bound failures:",bad[:20],len(bad))
