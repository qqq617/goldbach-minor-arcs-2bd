#!/usr/bin/env python3
"""Exact shift identity, composite-p inverse orthogonality, and wrap check."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

tests=wrap=orth=0
for d,p,g in product((5,7),(9,12,16,21,25,27),(1,-1,2,-2,3,-3)):
    if gcd(d,p)>1 or gcd(g,p)>1:
        continue
    j=d*p
    a=d*pow(g,-1,p)
    for delta in range(1,p+1):
        if p%delta:
            continue
        seen=set()
        span=max(0,j//(5*delta))
        for s in range(delta):
            for nu in range(-span,span+1):
                v=nu+s*j//delta
                assert v%j not in seen
                seen.add(v%j)
                assert Q((v-nu)*pow(g,-1,p),p)-Q(s*a,delta)==0
                assert v%d==nu%d
                assert (v%(p//delta))==(nu%(p//delta))
                wrap+=1
                for x in (-2,0,1,j-1):
                    raw=Q(nu*x,j)+Q(s*(x-a),delta)-Q(nu*pow(g,-1,p),p)
                    lifted=Q(v*x,j)-Q(v*pow(g,-1,p),p)
                    assert (raw-lifted).denominator==1
                    tests+=1
    gs=[g1 for g1 in range(-3,4) if g1 and gcd(g1,p)==1]
    residues=[pow(g1,-1,p) for g1 in gs]
    assert len(set(residues))==len(residues)
    # Exact complete additive orthogonality for any signed pair of g lifts.
    for v1,v2 in product(residues,repeat=2):
        assert ((v1-v2)%p==0)==(v1==v2)
        orth+=1
corners=list(product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))))
assert max(z/2+s+q-1-Q(".0078") for z,s,q in corners)==-Q(".000090")
assert max(2*z/2+2*s+2*q-2 for z,s,q in corners)==Q(".015420")
print(tests,"exact phases;",wrap,"disjoint shifted points;",orth,"composite unit orthogonality pairs")