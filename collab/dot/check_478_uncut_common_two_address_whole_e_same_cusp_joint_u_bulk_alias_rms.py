#!/usr/bin/env python3
from fractions import Fraction
from itertools import product
from math import gcd, lcm, sqrt
from random import Random
R=Random(478372)
for _ in range(18000):
    a,b=(R.choice([v for v in range(-80,81) if v]) for _ in range(2))
    if a==b: continue
    xi=R.choice([v for v in range(-177,178) if v])
    d=gcd(a,b)
    q=lcm(a,b)
    eta=(a-b)//d*(1 if a*b>0 else -1)
    x,y=abs(a)//d,abs(b)//d
    assert gcd(eta,x*y)==1 and gcd(x,y)==1
    assert gcd(xi*eta,q)<=d*gcd(xi,q)
    assert gcd(xi,q)<=gcd(xi,d)*gcd(xi,x)*gcd(xi,y)
    if x>y: x,y=y,x
    assert abs(d/sqrt(abs(a*b)*min(abs(a),abs(b)))-1/(sqrt(d)*x*sqrt(y)))<1e-12
for K,d in product(range(1,100),repeat=2):
    n=sum(x!=0 and x%d==0 for x in range(-K,K+1))
    assert n==2*(K//d) and n*d<=2*K
assert Fraction(5,2)*Fraction(147655,1000000)-Fraction(372000,1000000)==Fraction(-5725,2000000)
print("18000 signed gcd-phase cases, true nonzero endpoint and exact worst corner")
