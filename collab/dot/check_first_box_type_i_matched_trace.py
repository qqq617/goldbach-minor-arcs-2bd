#!/usr/bin/env python3
"""Exact Kl pair, Jacobi/Legendre, and matched-scale overlaps."""
from collections import Counter
from itertools import product,permutations
from functools import lru_cache

def divs(n):return [d for d in range(1,n+1) if n%d==0]
def divide(a,b,require=False):
    r=list(a);q=[0]*max(0,len(a)-len(b)+1)
    for j in range(len(a)-1,len(b)-2,-1):
        v=r[j];q[j-len(b)+1]=v
        for k,c in enumerate(b):r[j-len(b)+1+k]-=v*c
    if require:
        assert not any(r)
        return q
    return r[:len(b)-1]
@lru_cache(None)
def cyclo(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in divs(n)[:-1]:p=divide(p,cyclo(d),True)
    return tuple(p)
def eq(a,b,n):
    return not any(divide([a[i]-b[i] for i in range(n)],cyclo(n)))
def chi(p,a):
    a%=p
    if not a:return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
def finite():
    pairs=legendre=prodft=cubic=overlaps=0
    for p in (3,5,7,11,13,17):
        us=list(range(1,p));iv={a:pow(a,-1,p) for a in us}
        for m,n,x in product(us,repeat=3):
            left=Counter((a+b+x*(m*iv[a]+n*iv[b]))%p for a,b in product(us,repeat=2))
            right=Counter({0:p*int(m==n)})
            for s in range(p):
                for a in us:right[(a+s*x*iv[a])%p]+=chi(p,(s-m-n)**2-4*m*n)
            assert eq(left,right,p)
            pairs+=1
        for P,xi in product(us,range(p)):
            left=Counter()
            for y in range(p):left[xi*y%p]+=chi(p,y*y-4*P)
            right=(Counter({0:-1}) if xi==0 else
                   Counter((a+P*xi*xi*iv[a])%p for a in us))
            assert eq(left,right,p)
            prodft+=1
        g=next(a for a in us if len({pow(a,j,p) for j in range(p-1)})==p-1)
        log={pow(g,j,p):j for j in range(p-1)}
        for j in range(p-1):
            l=Counter()
            for n in us:l[-j*log[n]%(p-1)]+=sum(chi(p,w*(w-1)*(w-n)) for w in range(p))
            z=Counter()
            for w in us:z[-j*log[w]%(p-1)]+=chi(p,1-w)
            r=Counter()
            for a,b in product(z,repeat=2):r[(a+b)%(p-1)]+=chi(p,-1)*z[a]*z[b]
            assert eq(l,r,p-1)
            legendre+=1
        # Count the explicit cubic only on a fixed deterministic subsample.
        projective=[(1,b,c) for b,c in product(range(p),repeat=2)]+[(0,1,c) for c in range(p)]+[(0,0,1)]
        for i,(a,b,c,d) in enumerate(permutations(us,4)):
            S=(a+b)%p;Sp=(c+d)%p;P=a*b%p;Pp=c*d%p
            if i%127==0:
                C=0
                for v,w,t in projective:
                    y=(-v-w-t)%p
                    if (a*w*y*t+b*v*y*t+c*v*w*t+d*v*w*y)%p==0:C+=1
                DD=sum(chi(p,(t-S)**2-4*P)*chi(p,(t-Sp)**2-4*Pp) for t in range(p))
                assert C-p-2==DD
                cubic+=1
            sm=[(a+b-c-d)%p==0,(a+c-b-d)%p==0,(a+d-b-c)%p==0]
            pm=[(a*b-c*d)%p==0,(a*c-b*d)%p==0,(a*d-b*c)%p==0]
            assert sum(sm)<=1 and all(not(x and y) for x,y in zip(sm,pm))
            if sum(sm)+sum(pm)>1:
                assert set((a,b,c,d))==set((-x%p for x in (a,b,c,d)))
                overlaps+=1
    return pairs,legendre,prodft,cubic,overlaps
if __name__=="__main__":
    print("Quadratic Kl pairs, Mellin blocks, product FFT, cubic links, opposite overlaps:",finite())
