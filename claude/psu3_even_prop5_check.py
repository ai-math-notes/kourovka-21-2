# Independent check (Claude) of round4 Prop 5 item 1 for EVEN q = 2^f:
# for every odd prime s | |PSU(3,q)|, the proportion of elements of order prime to s is > 1/s.
# Lower bounds use only regular semisimple elements of maximal tori of SU(3,q):
#   C: (q+1)^2, |W|=6, reg = (q+1)^2 - 3(q+1) + 2d
#   D: q^2-1,   |W|=2, reg >= q^2-1 - (q+1) - 6 ; the q-2 elements with alpha in F_q^*\{1} are regular, order | q-1
#   E: q^2-q+1, |W|=3, reg = q^2-q+1 - d
# Proportion of SU covered by regular elements of torus T = reg(T)/(|W_T| |T|).
from fractions import Fraction as F
from sympy import primefactors
bad = []
for f in range(2, 61):
    q = 2**f; d = 3 if (q+1) % 3 == 0 else 1
    C = F((q+1)**2 - 3*(q+1) + 2*d, 6*(q+1)**2)
    Dlow = F(q*q-1-(q+1)-6, 2*(q*q-1))
    E = F(q*q-q+1-d, 3*(q*q-q+1))
    order = q**3*(q*q-1)*(q**3+1)//d
    for s in primefactors(order):
        if s == 2: continue
        if s == 3 and d == 3:
            # 3'-elements of PSU <-> 3'-elements of SU (bijection), so prop_PSU = 3 * prop_SU
            # E: 3 || q^2-q+1, regular 3'-elements = (q^2-q+1)/3 - 1 ; D: q-2 regular elements of order | q-1
            assert (q*q-q+1) % 3 == 0 and (q*q-q+1) % 9 != 0 and (q-1) % 3 != 0
            prop = 3*(F((q*q-q+1)//3 - 1, 3*(q*q-q+1)) + F(q-2, 2*(q*q-1)))
        elif (q-1) % s == 0:           # includes s=3 with d=1
            prop = C + E               # C, E tori have order prime to s
        elif (q+1) % s == 0:           # s >= 5 here
            prop = E
        else:                          # s | q^2-q+1, s != 3
            assert (q*q-q+1) % s == 0
            prop = C + Dlow
        if not prop > F(1, s): bad.append((f, s, float(prop)))
print("f=2..60, failures:", bad if bad else 0)
