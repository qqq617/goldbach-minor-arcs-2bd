#!/usr/bin/env python3
"""Exact prime-power unilateral cancellation, unit progression, and transition corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def rad(n):
    return __import__('math').prod(p for p in range(2,n+1) if n%p==0 and not any(p%k==0 for k in range(2,p)))

rows=0
for p,e in product((2,3,5,7),range(1,4)):
    q=p**e
    for a,b in product(range(min(q,9)),repeat=2):
        if (a%p==0)==(b%p==0): continue
        if e==1:
            image={(a*x+b*pow(x,-1,q))%q for x in range(1,q)}
            assert image==set(range(1,p))  # Ramanujan -1
        else:
            for x in range(1,q//p):
                if x%p==0: continue
                # The p lifted frequencies form a complete coset of p^{e-1}.
                image={(a*y+b*pow(y,-1,q))%q for y in (x+t*q//p for t in range(p))}
                assert image=={(a*x+b*pow(x,-1,q)+t*q//p)%q for t in range(p)}
            if q//p==1:
                assert e==1
        rows+=1

units=0
L=43*47*53*59
P=47*59
for u,n,H,A in product(range(1,45),range(1,29,2),(1,4,6,12),(6,27,47,175)):
    if gcd(u,L)!=1: continue
    d=gcd(gcd(u,n),A*H)
    v=u//d
    m=n//d
    n0=A*H//d
    bl=rad(gcd(v,m))
    br=rad(gcd(v,n0))
    assert gcd(bl,br)==1
    assert v%(bl*br)==0 and u%(d*bl)==0 and gcd(d*bl,P)==1
    assert n%(d*bl)==0
    units+=1

out1=[]; out2=[]
for s,g in product((147645,147655),(27200,28250)):
    b=223000
    r1=F(17*s-1000000-7*g,4)-F(3*b,2)
    r2=F(9*s-1000000-3*g,4)-F(b,2)
    out1.append(8*(1492+r1/2))
    out2.append(8*(1492+r2/2))
assert max(out1)==-6329 and max(out2)==-186769
assert all(x.denominator==1 and x<0 for x in out1+out2)
print(rows,"complete Ramanujan/vanishing checks;",units,
      "actual gcd/progression checks; native maxima",max(out1),max(out2),"/8000000.")
