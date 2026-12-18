#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def inv(x, n):
    return pow(x, -1, n) if n > 1 else 0

rng = Random(122621)
phases = level_cases = empty_d_t = empty_d_K = repeated_r = 0
for p,r,pp,rp in ((7,11,13,17),(5,7,11,13)):
    A=2**3*3**2*5**(p!=5)
    for t,d,v,K,sgn in product((1,2,3,4),(1,2,3,6),(1,rp),
                                (1,2,3,4,8,r,2*r,r*r,rp,pp),(-1,1)):
        if gcd(d,A)!=d or gcd(K,p*t*pp)>1:
            continue
        u=d*v
        C=r*K
        if gcd(u,t)>1:
            assert all(sgn*(K-t*z) % gcd(u,t) for z in range(u))
            empty_d_t+=1
            continue
        if gcd(u,K)>1:
            assert all(gcd(sgn*(K-t*z),K)>1
                       for z in range(u) if (K-t*z)%u==0)
            empty_d_K+=1
            continue
        assert gcd(u,r*p)==1
        # Complete finite sums: CRT is one-to-one even at repeated r in rK.
        for a in [1,C-1]+[rng.randrange(C) for _ in range(6)]:
            if gcd(a,C)>1:continue
            eta=(u*t*a)%(u*C)
            z=(K-sgn*eta)*inv(t,u*C)%(u*C)
            assert (K-t*z)%u==0 and (sgn*(K-t*z)-eta)%C==0
            for j,h in product((1,2,9,21),(1,2,3)):
                original=F(A*t*h*inv(p*eta,C),C)-F(sgn*j*z,u*C)
                after=F(-sgn*j*inv(t,u*r),u*r)+F(j*a+(A//d)*h*inv(p*v*a,C),C)
                assert (original-after).denominator==1
                phases+=1
                repeated_r+=K%r==0
        # Independent direct IE on the actual prime divisors of d*t*p'.
        primes=[l for l in range(2,d*t*pp+1)
                if d*t*pp%l==0 and all(l%i for i in range(2,int(l**.5)+1))]
        ie=0
        for bits in product((0,1),repeat=len(primes)):
            e=1
            for l,bit in zip(primes,bits):
                if bit:e*=l
            assert gcd(e,r*p*v)==1 and gcd(p*v,r*e)==1
            ie+=(-1)**sum(bits)*(K%e==0)
        assert ie==int(gcd(K,d*t*pp)==1)
        level_cases+=1
assert min(phases,level_cases,empty_d_t,empty_d_K,repeated_r)>0

old=0
for r,p,v,e,mA,mstar,J,H in product((7,11),(5,13),(1,17),(1,2,3,6,30),
                                    (1,2,3,5,6),(1,2,5,7,11),(1,11,100,1000),(1,5,10)):
    L=r*p*v*e
    m=mA*mstar
    if gcd(mA,mstar)>1 or L%m or e%mA or H>=r*p*v:continue
    left=F(mA,m*m)*(1+F(J*m,L))*(1+F(H*m,L))
    right=(1+F(J,L))*(1+F(H*mA,L))
    assert left<=right
    old+=1

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y
    B=p+e0-D
    f=N-B
    H=2*D-(1-N-B)
    assert 1+f+H==2*N+2*D
    assert H<D and f<D
    assert (f+2*D+H)/2-N==2*D-F('.5')
    corn.append(2*D-F('.5'))
assert max(corn)==F('-.099880')
print(f"{phases} exact signed CRT phases ({repeated_r} with r²|rK), {level_cases} exact raised-level IE cases")
print(f"{empty_d_t} impossible shared-t cases, {empty_d_K} impossible shared-K cases, {old} exact old-volume inequalities")
print(f"{len(corn)} rational frame corners, worst {float(max(corn)):+.6f}")
