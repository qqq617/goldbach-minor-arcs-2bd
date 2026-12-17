#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
from random import Random
rng=Random(89153)
def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

# The exact reduced rational phase and reciprocity, both signs of tau.
checks=0
for _ in range(6000):
    d,e=map(int,rng.sample([31,37,41,43,47,53,59],2))
    u=rng.choice([61,67,71])
    r,p=rng.sample([73,79,83,89,97,101,103],2)
    g,h=rng.randint(1,8),rng.randint(1,8)
    a,b=rng.choice([*range(-15,0),*range(1,16)]),rng.choice([*range(-15,0),*range(1,16)])
    D=d*e; c=u*r; W=g*e*a-h*d*b
    G0=gcd(g,h); U=g*e//G0; V=h*d//G0
    assert W and gcd(U,V)==1
    if W%p: continue
    tau=W//(p*G0)
    assert tau and (U*a-tau*p)%V==0
    assert (U*a-tau*p)//V==b
    raw=F((2*W*pow(D*p,-1,c))%c,c)
    reduced=F((2*G0*tau*pow(D,-1,c))%c,c)
    alt=F(-2*G0*tau*pow(c,-1,D),D)+F(2*G0*tau,c*D)
    assert raw==reduced and (reduced-alt).denominator==1
    checks+=1

# For the homogeneous lattice use all integral p coordinates to test rank,
# then test the prime primitive-vector conclusion with nonzero left digit.
rank1=0
for U,V in product(range(2,22),repeat=2):
    if gcd(U,V)>1: continue
    for tau in [*range(-10,0),*range(1,11)]:
        for H,S in [(2,6),(3,7),(4,11),(2,19)]:
            B=[(a,p) for a in range(-H,H+1) for p in range(-S,S+1)
               if (U*a-tau*p)%V==0 and (a or p)]
            if not B: continue
            x,y=B[0]
            if any(x*p-y*a for a,p in B): continue
            feasible=[(a,p) for a,p in B if a and abs(p)>H and prime(abs(p))]
            assert len(feasible)<=2
            if feasible: rank1+=1
assert rank1

# Arc-to-short-integer hyperbola conversion with genuine unit lambda,
# composite moduli, rectangles of varying width, and wrap representatives.
arc_checks=0
for d,e in [(11,13),(19,23),(31,41),(47,53)]:
    D=d*e
    for _ in range(100):
        S=rng.randint(d,2*d)
        T=rng.randint(3,d)
        y0=rng.randint(-D,2*D)
        lam=rng.randrange(1,D)
        if gcd(lam,D)!=1: continue
        n=isqrt(T)+1
        y1,j=min((min((y0*j)%D,(-y0*j)%D),j) for j in range(1,n+1))
        assert y1*n<=D
        y1=(j*y0+D//2)%D-D//2
        for r in range(S,2*S+1):
            if gcd(r,D)!=1: continue
            base=(lam*pow(r,-1,D)-y0)%D
            for z in range(-2,3):
                y=y0+base+z*D
                if abs(y-y0)>D//T: continue
                b=r*(j*(y-y0)+y1)
                assert b and b%D==(j*lam)%D
                assert abs(b)<=2*S*(n*(D//T)+abs(y1))
                assert (b//r-y1)//j+y0==y
                arc_checks+=1
assert arc_checks

# An artificial p=r coefficient is defined by the already-reduced phase,
# never by a nonunit inverse. All repeated-prime mask bookkeeping is literal.
ps=[73,79,83,89]
for r in ps:
    bags=[{p:rng.randint(-9,9) for p in ps if p!=r} for _ in range(3)]
    allval=dsval=rep2=rep3=0
    for t in product(*(m.items() for m in bags)):
        pp=tuple(x[0] for x in t)
        val=t[0][1]*t[1][1]*t[2][1]
        allval+=val
        if len(set(pp))==3: dsval+=val
        elif len(set(pp))==2: rep2+=val
        else: rep3+=val
    assert allval==dsval+rep2+rep3
    assert allval==sum(bags[0].values())*sum(bags[1].values())*sum(bags[2].values())
corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
f=lambda n,s,q:n+s-q
assert max(6*h(n,s,q)-3*s+(s-h(n,s,q)-n)/2 for n,s,q in corners)==F('-.055445')
assert max(5*h(n,s,q)-3*s for n,s,q in corners)==F('-.136880')
assert min(h(n,s,q)+n-s for n,s,q in corners)==F('.1423')
assert max(f(n,s,q)+n-s-h(n,s,q) for n,s,q in corners)==F('-.13464')
print(checks,'edge reciprocity checks;',rank1,'nonvacuous rank-one cases;',arc_checks,'arc-to-divisor checks; exact corners pass.')
