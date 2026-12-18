#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

base,near,full=[],[],[]
for U,V,D,p,e in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006'),
    ('0.49995','0.50000'),('0.06245','0.06250')]]):
    N=U+V
    B=p+e-D
    J=1-N-B
    H=2*D-J
    f=N-B
    assert J>0 and f>F('.0008') and F('.018')>F('.0008')
    assert max(f+2*D,H+2*D)<4*D
    base.append(2*D-N)
    near.append(2*D-N+F('.018')/2+F('.0008')/2)
    full.append(near[-1]+H)
assert max(base)==F('-.009780')
assert max(near)==F('-.000380')
assert max(full)==F('.172080')

# Actual g-pooling DFT collisions with an auxiliary old shift; signs are irrelevant.
rows=0
for r,rp in ((11,17),(13,19),(17,23)):
    R=r*rp
    for a,d,d1,G in product((2,3,5),(1,2,3,4),(1,2,3,5),range(2,11)):
        if gcd(a*d1,R)!=1:
            continue
        gs=[g for g in range(G,2*G) if g%d==0 and gcd(g,R)==1]
        for g,h in product(gs,repeat=2):
            assert (d1*(pow(a*g,-1,R)-pow(a*h,-1,R)))%R==0 if g==h else (d1*(pow(a*g,-1,R)-pow(a*h,-1,R)))%R!=0
            rows+=1

# Unique ordered prime-product multiplicity, including permitted distinct pairs.
right=[11,13,17,19,23,29,31]
products={}
for p,r in product(right,repeat=2):
    if p!=r:
        products[p*r]=products.get(p*r,0)+1
assert max(products.values())==2
for J in range(1,36):
    count=sum(m1*m2 for n1,m1 in products.items() for n2,m2 in products.items() if abs(n1-n2)<=J)
    assert count<=4*len(products)*(2*J+1)
print(f"{len(near)} corners, {rows} pool frequency pairs, 35 product intervals")
print(f"near {float(max(near)):.6f}, unmatched envelope {float(max(full)):.6f}")
