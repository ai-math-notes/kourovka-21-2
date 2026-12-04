# For every prime r<3100 (and r=2): which m in [9,3000] are NOT sums of distinct odd primes != r ?
N=3000
def primes(b):
    s=bytearray([1])*b; s[0:2]=b"\x00\x00"
    for i in range(2,int(b**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(b) if s[i]]
odd=[q for q in primes(3100) if q>2]
mask=(1<<(N+1))-1
worst={}
for r in [2]+odd:
    bs=1
    for q in odd:
        if q!=r: bs=(bs|(bs<<q))&mask
    miss=[m for m in range(1,N+1) if not (bs>>m)&1]
    worst[r]=max(miss)
big=sorted(worst.items(),key=lambda t:-t[1])[:6]
print('largest non-representable m per r (top):',big)
print('r=7 ->',worst[7],' r=3 ->',worst[3],' r=5 ->',worst[5])
