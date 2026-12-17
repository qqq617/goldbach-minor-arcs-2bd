#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod

labels = (31, 37, 43, 61, 67, 73, 79)
levels = (83, 89, 97, 101, 103, 107)
paired = modular = 0
for ys in product(labels, repeat=4):
    mult = Counter(ys[:2])
    mult.subtract(ys[2:])
    B = prod(mult)
    J = sum(a*(B//u) for u,a in mult.items())
    assert (J==0) == (Counter(ys[:2])==Counter(ys[2:]))
    for u,a in mult.items():
        if a:
            assert J % u == a*(B//u) % u != 0
    paired += 1
    for p in levels:
        t = sum(pow(u,-1,p) for u in ys[:2])-sum(pow(u,-1,p) for u in ys[2:])
        assert (t%p==0)==(J%p==0)
        modular += 1

# Exact signed grouping and four-distinct restriction, with complex
# phases unnecessary because the matched chirp cancels in each cell.
R = (7,11,13,17,19)
ell=30
b1 = {(p,r):(p+2*r)*(1 if (p+r)%3 else -1) for p in R for r in R if p!=r}
b2 = {(p,r):(3*p-r)*(1 if (p-r)%3 else -1) for p in R for r in R if p!=r}
def match(x,y):
    return x[0]*x[1]%ell==y[0]*y[1]%ell

want=sum(b1[x]*b2[y] for x in b1 for y in b2 if match(x,y) and len(set(x+y))==4)
total=0
for cc in product(range(4), repeat=len(R)):
    c=dict(zip(R,cc))
    a,e=Counter(),Counter()
    for x,b in b1.items():
        if [c[p] for p in x]==[0,1]:
            a[x[0]*x[1]%ell] += b
    for y,b in b2.items():
        if [c[p] for p in y]==[2,3]:
            e[y[0]*y[1]%ell] += b
    total += sum(a[z]*e[z] for z in a)
assert want != 0
assert Fraction(total,4**len(R))==Fraction(want,4**4)

# Both modular contrast orientations have the asserted degree bound.
for ell in (35, 55, 77):
    units = [u for u in range(1,ell) if all(u%p for p in (5,7,11) if ell%p==0)]
    for a in units:
        for J in range(5):
            edges = [(z,y) for z in units for y in units if min(a*(y-z)%ell,a*(z-y)%ell)<=J]
            assert all(n<=2*J+1 for n in Counter(z for z,y in edges).values())
            assert all(n<=2*J+1 for n in Counter(y for z,y in edges).values())

sigma,q=Fraction(".300185"),Fraction(".5625")
assert sigma+3*q-2==Fraction("-.012315")
assert sigma+3*q-2+Fraction(".012")==Fraction("-.000315")
print(f"{paired} rational multisets; {modular} modular collisions; exact four-color extraction and two corners")
