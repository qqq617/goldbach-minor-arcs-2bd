from functools import lru_cache
from itertools import product
from math import gcd
from check_555 import wave


def coeff(s,h):
    return (1+h/(2*s))+1j*(1-2*(s%3))/(abs(h)+1)


@lru_cache(None)
def column(s,H):
    return tuple(sum(coeff(s,h)*wave(-u*h,s) for h in range(-H,H+1) if h)
                 for u in range(s))


def z(s,H,c,x):
    if c%s==0:
        return 0j
    return column(s,H)[x*pow(c,-1,s)%s]


def average(s,H):
    return sum(abs(v)**2 for v in column(s,H))/s


def finite():
    left=(11,13)
    right=(17,19)
    H=3
    ep=0.
    a={(s,t):1+(s-t)/18+1j*(s%4+t%7)/8 for s,t in product(left,right)}
    counts=0
    for s in left+right:
        assert abs(sum(column(s,H)))<1.e-9
        ep=max(ep,abs(average(s,H)-sum(abs(coeff(s,j))**2 for j in range(-H,H+1) if j)))
    for c in range(1,36):
        for x in range(-180,181):
            if gcd(c,x)!=1:
                continue
            if c==1:
                assert x%c==0
            else:
                assert x%c!=0
            for s in left:
                R=sum(a[s,t]*z(t,H,c,x) for t in right)
                alt=sum(abs(a[s,t]*z(t,H,c,x)) for t in right)
                extra=sum(abs(a[s,t])**2 for t in right)*sum(abs(z(t,H,c,x))**2 for t in right)
                assert abs(R)<=alt+1.e-10 and alt**2<=extra+1.e-10
            counts+=1
    mod=right[0]*right[1]
    for s in left:
        for c in (1,2,11,17,19,34):
            lhs=sum(abs(sum(a[s,t]*z(t,H,c,x) for t in right))**2 for x in range(mod))
            rhs=mod*sum(abs(a[s,t])**2*average(t,H) for t in right if c%t)
            ep=max(ep,abs(lhs-rhs))
    assert ep<1.e-8
    print('primitive directions, max error',counts,ep)
    modes=set()
    for s in left+right:
        for c in range(1,s):
            x=[(-h*pow(c,-1,s))%s for h in range(-H,H+1) if h]
            assert len(set(x))==2*H
            modes.update((j,s) for j in x)
    assert all(i*t-j*s for (i,s),(j,t) in product(modes,repeat=2) if (i,s)!=(j,t))
    print('reduced frequencies',len(modes))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(564,'WeightedRowsOnPrimitiveDirections')
