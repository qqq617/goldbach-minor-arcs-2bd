#!/usr/bin/env python3
from fractions import Fraction as F
import math, random
Z=random.Random(478)
checked=0
for _ in range(14000):
    r,s,rp,t=Z.sample((5,7,11,13,17,19,23),4)
    p=r*s;Q=rp*t;L=p*Q
    f=Z.randrange(2,143)
    while math.gcd(f,L)>1:f=Z.randrange(2,143)
    A=Z.randrange(1,2000)
    while math.gcd(A,L)>1:A=Z.randrange(1,2000)
    y=Z.randrange(-20,21);g=Z.randrange(1,20); sg=Z.choice((-1,1)); yp=y-sg*g
    B=y+s*t*((yp-y)*pow(s*t,-1,r*rp)%(r*rp))
    cs=[e for e in range(1,f) if math.gcd(e+f*B,f*L)==1]
    if not cs:continue
    eta0=Z.choice(cs)
    xi0=A*pow(eta0,-1,f)%f
    j=Z.randrange(-Q,Q+1)
    while math.gcd(j,Q)>1:j=Z.randrange(-Q,Q+1)
    ell=Z.randrange(-p,p+1)
    while math.gcd(ell,p)>1:ell=Z.randrange(-p,p+1)
    gam=ell*Q+j*p
    assert math.gcd(gam,L)==1
    E=eta0+f*B
    X=A*pow(E,-1,L)*pow(f,-1,L)-xi0*pow(f,-1,L)
    for sign in (-1,1):
        before=-sign*F(gam*X,L)-sign*F(xi0*gam,f*L)
        after=-sign*F(A*gam*pow(E,-1,f*L),f*L)
        assert (before-after).denominator==1
    checked+=1
assert checked>13000
print(checked,'rank-one signed-shift/CRT checks (nonempty exact fibres)')

import cmath
for r,s in ((5,7),(3,11),(7,13)):
    p=r*s
    coeff={a:(1+(a*a)%p)/p for a in range(-2*p,2*p)}
    for h in range(p):
        term={a:v*cmath.exp(-2j*math.pi*a*h/p) for a,v in coeff.items()}
        lhs=sum(v for a,v in term.items() if math.gcd(a,p)==1)
        rhs=sum(term.values())-sum(v for a,v in term.items() if a%r==0)-sum(v for a,v in term.items() if a%s==0)+sum(v for a,v in term.items() if a%p==0)
        assert abs(lhs-rhs)<1e-10
print('159 full-minus-single-plus-double p-unit digit checks')
