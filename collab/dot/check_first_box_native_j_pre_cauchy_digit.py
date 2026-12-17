#!/usr/bin/env python3
"""Finite phase, injection, and frame audit for the pre-Cauchy native J digit cut."""
from fractions import Fraction as F
from itertools import product
from math import gcd

checks = rho_shared = div_shared = 0
images = {}
for u, r, A in ((37, 67, 101), (41, 71, 103), (43, 73, 107)):
    c = u*r
    for d0, delta in product((11, 13, 17, 19, 23, 29, 31), (1, 2, 3)):
        for g in range(1, (u-d0)//(2*delta)+1):
            if (u-d0) % (delta*g) or gcd(g,d0) != 1:
                continue
            ell = (u-d0)//(delta*g)
            for b in (24, 27, 32, 40, 48, 63, 72, 75, 80, 125):
                for digit in range(1, b+1):
                    if b % digit:
                        continue
                    bp = b//digit
                    rho = gcd(g, bp)
                    cp = c*bp//rho
                    M = c*b
                    x = A*g*pow(d0,-1,M) % M
                    xp = A*(g//rho)*pow(d0,-1,cp) % cp
                    assert gcd(xp,cp) == 1
                    x0 = A*g*pow(d0,-1,c) % c
                    assert (rho*xp-x0) % c == 0
                    key = (b,digit,rho,delta,cp,xp)
                    record = (u,r,d0,g,ell)
                    assert images.setdefault(key,record) == record
                    for v,h in product((5,7,9,15,53,59), (-13,-1,1,5,12)):
                        assert (gcd(v,M)==1) == (gcd(v,cp)==gcd(v,digit*rho)==1)
                        if gcd(v,M) != 1 or gcd(h,bp)!=1:
                            continue
                        a = digit*h
                        assert gcd(a,b) == digit
                        lhs = F(A*g*a*pow(d0,-1,M)*pow(v,-1,M),M)
                        rhs = F(h*xp*pow(v,-1,cp),cp)
                        assert (lhs-rhs).denominator == 1
                        checks += 1
                        rho_shared += gcd(rho,bp//rho)>1
                        div_shared += gcd(digit,bp)>1
assert rho_shared and div_shared

gamma_checks = gamma_nonunit = 0
for p0,j in ((5,1),(5,2),(7,3),(11,8),(13,9)):
    b = p0*j
    for v,a in product(range(1,b+1), range(-2*b,2*b+1)):
        if gcd(v,b)!=1 or not a:
            continue
        gamma = a*pow(v,-1,b)%b
        assert (gamma % p0!=0)==(a % p0!=0)
        gamma_checks += 1
        gamma_nonunit += gamma % p0!=0 and gcd(gamma,b)>1
assert gamma_nonunit>0

corners=0
max_b = [F(-9),F(-9)]
max_p = [F(-9),F(-9)]
for n,r,ell,lam,tail,q in product(*[tuple(map(F,s.split())) for s in (
    ".25995 .26005", ".29989 .300185", ".199815 .20006",
    ".06245 .0625", "0 .00262", ".5624 .5625")]):
    sigma = r+lam
    h=n+sigma+q-1
    C=n+sigma
    C0=n+r
    vals = []
    for d in (lam,lam-tail):
        # D-th shell: after fourth-power summing B outer choices and
        # using (C0 N)^3 and (S H/D)^2, divide by C^8.
        expr=(4*lam+3*(C0+n)+2*(C0+lam-d)+2*(sigma+h-d)-8*C,
              4*lam+3*(C0+n)+(3*sigma+h-d)+2*(sigma+h-d)-8*C)
        assert expr==(2*h-sigma+lam-4*d,3*h-2*n+lam-3*d)
        vals.append(expr)
    max_b=list(map(max,max_b,vals[0]))
    max_p=list(map(max,max_p,vals[1]))
    corners+=1
assert max_b==list(map(F,("-0.179615","-0.089395")))
assert max_p==list(map(F,("-0.169135","-0.081535")))
print("phase identities:",checks,"rho common:",rho_shared,"digit common:",div_shared)
print("injection records:",len(images),"gamma cases:",gamma_checks,"gamma unit only at p0:",gamma_nonunit)
print("corners:",corners,"b axis:",*[str(x) for x in max_b],
      "p0 axis:",*[str(x) for x in max_p])
