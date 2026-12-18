#!/usr/bin/env python3
"""Reduced-modulus Poisson, z pooling, and lower-B corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

counts=[0]*8
for d,d1,z,z1,a,be,A,g in product((1,4,5,6,7),(1,4,5,6,7),
                    (-5,-2,1,3,7),(-5,-2,1,3,7),(1,2),(1,11),(13,17),(1,3)):
    D=lcm(d,d1)
    if gcd(z,d)>1 or gcd(z1,d1)>1 or gcd(a*be*A,D)>1: continue
    inv=pow(z,-1,d) if d>1 else 0
    inv1=pow(z1,-1,d1) if d1>1 else 0
    if gcd(z,d1)>1 or gcd(z1,d)>1: counts[0]+=1
    for v,v1 in ((-2,3),(1,1),(4,-3)):
        s=A*g*(v*(D//d)*inv-v1*(D//d1)*inv1)
        for m in (19,23,29):
            if gcd(m,D)>1: continue
            invm=pow(a*be*m,-1,D) if D>1 else 0
            e=F(s*invm,D)
            h=F(A*g*v*(pow(a*be*z*m,-1,d) if d>1 else 0),d)
            h-=F(A*g*v1*(pow(a*be*z1*m,-1,d1) if d1>1 else 0),d1)
            assert (e-h).denominator==1
            ell=(s*invm)%D
            assert (ell*a*be*m-s)%D==0
            delta=gcd(ell,D)
            assert ((m+D//delta)*ell*a*be-s)%D==0
            counts[1]+=1
for R,V,U in ((54,2,3),(45,3,5),(5,5,5),(7,7,4),(1,3,3)):
    mod_groups={}
    rat_groups={}
    for d,v,u in product(range(R,2*R+1),range(-V,V+1),range(-U,U+1)):
        if not v or not u or gcd(u,d)>1: continue
        theta=F(v*(pow(u,-1,d) if d>1 else 0),d)
        key=theta%1
        mod_groups.setdefault(key,[]).append((d,v,u))
        rat_groups.setdefault(F(v,d*u),[]).append((d,v,u))
    for recs in mod_groups.values():
        for (d,v,u),(D,V1,U1) in product(recs,repeat=2):
            h=gcd(d,D)
            assert v%(d//h)==0 and V1%(D//h)==0
            assert ((v//(d//h))*U1-(V1//(D//h))*u)%h==0
            if 2*V*U<R:
                assert F(v,d*u)==F(V1,D*U1)
                counts[2]+=1
            elif F(v,d*u)!=F(V1,D*U1):
                counts[3]+=1
            counts[4]+=1
    for recs in rat_groups.values():
        for d,v,u in recs:
            # Signed packed denominators, suppressing their different divisors.
            nn=d*u
            assert len({b*h for b,e,h in recs})*abs(nn)<=4*R*U*gcd(nn,v)
            counts[5]+=1

o=w=F(-20)
for z,s,q in product(*[(F(a),F(b)) for a,b in (
     ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    o=max(o,3*z-3*s/2-q);w=max(w,2*z+s-q-2*F('.1600'))
    counts[6]+=1
assert o==F('-.142085') and w==F('-.002115')
for D,U in product(range(1,82),range(1,43)):
    lhs=sum(gcd(ell,D) for ell in range(1,U+1))
    rhs=U*sum(D%d==0 for d in range(1,D+1))
    assert lhs<=rhs
    counts[7]+=1
assert all(counts)
print("finite checks",counts)
print("exact off, wrap corners",float(o),float(w))
