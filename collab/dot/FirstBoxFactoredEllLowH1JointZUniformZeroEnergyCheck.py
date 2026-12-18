#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

counts=[0]*7
for d,d1,n,n1,u,u1 in product(range(1,14),range(1,14),
                    (-5,-3,-1,1,2,4),(-5,-3,-1,1,2,4),
                    (-4,-2,1,3,5),(-4,-2,1,3,5)):
    if gcd(u,d)>1 or gcd(u1,d1)>1: continue
    ih=pow(u,-1,d) if d>1 else 0
    ih1=pow(u1,-1,d1) if d1>1 else 0
    if (F(n*ih,d)-F(n1*ih1,d1)).denominator!=1: continue
    h=gcd(d,d1)
    a,b=d//h,d1//h
    assert n%a==0 and n1%b==0
    v,v1=n//a,n1//b
    assert v and v1
    assert (v*u1-v1*u)%h==0
    counts[0]+=1
    if v*u1!=v1*u: counts[1]+=1
    if min(d,d1)==1: counts[2]+=1

for M,U,h in product(range(0,20),range(0,15),range(1,30)):
    A=M*U
    products={n*u for n in range(-M,M+1) for u in range(-U,U+1) if n and u}
    pairs=sum(sum(t%h==t1%h for t1 in products) for t in products)
    assert pairs<=2*A*(1+2*A//h)
    if not A: assert not pairs
    counts[3]+=1
    if not A: counts[4]+=1

for R,V,U in product(range(1,22),range(1,13),range(1,11)):
    S=F(0)
    harmonic=F(0)
    for h in range(1,2*R+1):
        M=F(V*h,R)
        S+=F(R,h)**2*(M*U+(M*U)**2/h)
        harmonic+=F(1,h)
    assert S==(R*V*U+V*V*U*U)*harmonic
    counts[5]+=1

upper=[]
for z,s,q in product(*[(F(a),F(b)) for a,b in (
     ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    upper.append((3*z-3*s/2-q,z+s-q-F('.0280')))
    counts[6]+=1
assert tuple(map(max,zip(*upper)))==(F('-.142085'),F('-.000165'))
assert all(counts)
print("finite checks",counts)
print("off and natural-threshold exact corners",tuple(float(max(x)) for x in zip(*upper)))
