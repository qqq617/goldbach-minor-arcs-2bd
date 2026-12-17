#!/usr/bin/env python3
from math import gcd, pi
import cmath, random
from fractions import Fraction
R=random.Random(478)
def primitive_root(p):
    return next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
def charlist(p):
    b=primitive_root(p);log={pow(b,j,p):j for j in range(p-1)}
    return [lambda x,k=k:0 if x%p==0 else cmath.exp(2j*pi*k*log[x%p]/(p-1)) for k in range(p-1)]
I=0
for r,rp in ((5,7),(7,13),(11,17),(11,19)):
    Cr,Cp=charlist(r),charlist(rp)
    for _ in range(300):
        u=R.randrange(1,r);v=R.randrange(1,rp)
        g=R.randrange(1,r*rp)
        if gcd(g,r*rp)>1:continue
        lhs=(g%r==u)*((g%rp==v)-1/(rp-1))
        a=sum(c(g)*c(u).conjugate() for c in Cr)/(r-1)
        b=sum(c(g)*c(v).conjugate() for c in Cp[1:])/(rp-1)
        assert abs(lhs-a*b)<1e-11
        eta=R.randrange(-100,101);f=R.randrange(1,r)
        C=R.randrange(1,r);B=R.randrange(1,r)
        holes=[gg for gg in range(1,r) if (B*eta-f*C*gg)%r==0]
        assert len(holes)<=1
        I+=1
assert Fraction(12000,10**6)-Fraction(28000,2*10**6)==Fraction(-2,1000)
print(I,'exact local char/one-hole checks')
