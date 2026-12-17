#!/usr/bin/env python3
"""True gcd/factor support, absence of the raw zero form, and comparison corners."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

test=prime_mult=0
primes=(5,7,11,13,17,19,23,29,31,37,41,43)
for u,d in product(primes[:6],repeat=2):
    if u==d:
        continue
    for g in range(-min(u,d)+1,min(u,d)):
        if not g or (u-d)%g or gcd(u,g)>1 or gcd(d,g)>1:
            continue
        for p in range(20,45):
            if gcd(p,g*u)>1:
                continue
            t=d*p
            assert gcd(t,u*g)==1
            for A in (2,4,11,34):
                if gcd(t,A)>1:
                    continue
                assert not (A*g)%t==0
                sign=1 if g>0 else -1
                n0,j0=abs(g),-sign*t
                assert gcd(n0,j0)==1 and (g,t)==(sign*n0,-sign*j0)
                test+=1
                prime_mult+=p in primes
assert test and prime_mult
corners=list(product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))))
assert Q("-.000165")/2==-Q(".0000825")
assert max(2*z+s-1 for z,s,q in corners)==-Q(".119715")
assert max(Q(".4096")-(1-q) for z,s,q in corners)==-Q(".027900")
assert max(Q(".1196")-(1-z-q) for z,s,q in corners)==-Q(".027850")
print(test,"factored support cases;",prime_mult,"true prime p cases")
