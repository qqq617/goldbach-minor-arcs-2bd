#!/usr/bin/env python3
"""Exact periodic labels and numerical roots-of-unity check for (5)–(6)."""
from fractions import Fraction as Q
from math import gcd, isqrt, pi
from cmath import exp
from itertools import product
def mu(n):
    k=0
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            n//=p
            if n%p==0: return 0
            k+=1
    return (-1)**(k+(n>1))
def e(a,m): return exp(2j*pi*a/m)
def divisors(m): return [d for d in range(1,m+1) if m%d==0]
def legendre(ell):
    squares={i*i%ell for i in range(1,ell)}
    return lambda v: (0 if v%ell==0 else (1 if v%ell in squares else -1))
nchecks=0
for f,ch in [(1,lambda v:1)]+[(p,legendre(p)) for p in (3,5,7,11)]:
    tau=sum(ch(a)*e(a,f) for a in range(f))
    for mult in range(1,21):
        R=f*mult
        assert all((R//d)%f==0 for d in divisors(R) if gcd(d,f)==1)
        for y in range(R):
            direct=sum(ch(nu)*e(nu*y,R) for nu in range(R) if gcd(nu,R)==1)
            predicted=0
            for d in divisors(R):
                if gcd(d,f)>1: continue
                D=R//(d*f)
                if y%D==0: predicted+=tau*mu(d)*ch(d)*D*ch(y//D)
            assert abs(direct-predicted)<1e-9
            nchecks+=1
for z,s,q in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))):
    h=z+s+q-1
    assert z-2*h<=Q("-.01453")
    assert z-2*h+2*Q(".0152")<=Q(".01587")
    assert z-2*h+2*Q(".0072")<=Q("-.00013")
    assert Q(".0152")+h-s < 0 and s-z-h < 0 and s+h-2*z < 0
print(nchecks,"Gauss progression checks and exact corner inequalities passed")
