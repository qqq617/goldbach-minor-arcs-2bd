#!/usr/bin/env python3
"""Exact joint gcd reconstruction, P-period permutation, and u-conductor corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

primes=(43,47,53,59)
r,s,t1,t2=primes
L=r*s*t1*t2
P=s*t2
D=r*t1
B=t1*t2
C=r*s
count=nonunit=0
for A in (1,8,45,150,294,12*25*11):
    assert gcd(A,L)==1
    for u,n,H in product(range(1,53), range(1,52,3), (1,6,8,9,20,25,36,72,105)):
        if gcd(u,L)!=1: continue
        d=gcd(gcd(u,n),A*H)
        v=u//d
        a=gcd(d,A)
        w=d//a
        assert A%a==H%w==n%d==0
        assert u==a*w*v and gcd(d,P)==1
        assert gcd(L*u,gcd(n,A*H))==d
        count+=1
        if a>1: nonunit+=1

for d in (1,2,8,12,27,47*59+1):
    assert gcd(d,P)==1
    assert len({(d*m*pow(D,-1,P))%P for m in range(P)})==P

g=17
H=g*(B+C)
assert gcd(H,L)==1 and g<min(r,s)
d0=B+C
u=d0*17
n=23*d0
assert gcd(u,L)==1 and u//gcd(gcd(u,n),H)<=17

raw=[]
for s,g,x in product((147645,147655),(27200,28250),(-116000,-83000,-2000,0,4000)):
    q=187000
    amp=min(0,x)
    E1=5*s-1000000-g+x+amp+F(3*q,2)
    E2=F(5*s-1000000-g,2)+amp+F(q,2)
    raw.append((E1,E2))
first=max(x for x,y in raw)
second=max(y for x,y in raw)
assert first==-4425 and second==F(-101925,2)
assert 4000000*(F(1492,1000000)+first/2000000)==-2882
assert 4000000*(F(1492,1000000)+second/2000000)==-95957
assert all(F(1492)+x/2<0 and F(1492)+y/2<0 for x,y in raw)
print(count,"exact gcd reconstructions (",nonunit,"with a>1 ),",len(raw),
      "corners; native maxima -2882 and -95957 / 4000000.")
