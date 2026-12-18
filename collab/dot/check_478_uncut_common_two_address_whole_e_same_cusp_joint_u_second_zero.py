#!/usr/bin/env python3
from cmath import exp,pi
from fractions import Fraction
from itertools import product
from math import gcd
for q,a in product(range(2,80),range(-35,36)):
    cr=sum(exp(2j*pi*a*v/q) for v in range(q) if gcd(v,q)==1)
    assert abs(cr)<=gcd(q,a)+1e-8
for Q,K,A in product(range(2,70),range(1,23),(2,3,13,28,30)):
    d=[d for d in range(1,Q+1) if Q%d==0]
    s=sum(gcd(Q,A*x) for x in range(1,K+1))
    upper=gcd(Q,A)*sum(t*(K//t) for t in d)
    assert s<=upper<=gcd(Q,A)*K*len(d)
mx=max((3*Fraction(s,1000000)-Fraction(g,1000000)-1)/2
       for s,g in product((147645,147655),(27200,28250)))
assert mx==Fraction(-584235,2000000)
print("Ramanujan, nonzero divisor endpoint, exact corner",mx)
