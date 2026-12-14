"""Full projective lines, including infinity, on non-orthogonal ellipses."""
from collections import Counter
from cmath import exp
from math import ceil,gcd,hypot,pi,prod
from check_566 import kernel


def line(p,c,x):
    if c%p:
        return x*pow(c,-1,p)%p
    return p if x%p else None


def directions(a,b,d,M):
    # |(a*c + b*x, d*x)| <= M, with a,d > 0
    K=ceil(M/d)
    for x in range(-K,K+1):
        for c in range(max(0,ceil((-M-b*x)/a)),1+int((M-b*x)/a)):
            if not c and x!=1:
                continue
            r=hypot(a*c+b*x,d*x)
            if r<=M and gcd(c,x)==1:
                yield c,x,r


def finite():
    shapes=((1,0,1),(1.25,.375,.8),(.125,-3.25,8.),(4,-3.5,.25))
    ps=(2,3,5,7,11)
    F={p:[complex(i-p/2,3*i*i-p*(2*p+1)/2) for i in range(p+1)]
       for p in ps}
    z=0
    for p in ps:
        assert sum(F[p])==0 and F[p][p]
        for i in range(p):
            for j in range(p):
                l=line(p,i,j)
                v=0 if l is None else F[p][l]
                h=sum(F[p][line(p,c,x)]*exp(2j*pi*((i*x-j*c)%p)/p)
                      for c in range(p) for x in range(p) if c or x)
                assert abs(h-p*v)<1.e-9
                z+=1
    k=0
    err=0.
    for a,b,d in shapes:
        assert abs(a*d-1)<1.e-12
        for M in (1,3,6,21,60):
            rays=list(directions(a,b,d,M))
            for P in ((2,),(5,),(7,11),(2,3,5),(2,3,5,7)):
                freq=Counter(tuple(line(p,c,x) for p in P) for c,x,r in rays)
                assert max(freq.values(),default=0)<=1+pi*M*M/prod(P)
                k+=len(freq)
        for P in ((2,),(2,7),(3,5),(2,3,5)):
            M=4.25
            D=prod(P)/M
            t=0j
            for T in (M,D):
                for c,x,r in directions(a,b,d,5*T):
                    t+=M/T*kernel(r/T,P)*prod(F[p][line(p,c,x)]/p**2 for p in P)
            err=max(err,abs(t))
    assert err<1.e-9
    print('local identities, occupied lines, max error',z,k,err)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(567,'PrimitiveDirectionsAtPrimeLevel')
