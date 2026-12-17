#!/usr/bin/env python3
"""Finite checks for the larger physical zero-left numerator ratio."""

from fractions import Fraction as F
from itertools import product
from math import gcd

hits = nonunit_g = shortened = negative = 0
for u, r in product((11, 13, 17, 19), (5, 6, 7, 8, 9, 10, 12)):
    if gcd(u, r) > 1:
        continue
    modulus = u*r
    rows = [(s*t, h*t-j*s)
            for s, t in product(range(7, 21), repeat=2) if gcd(s*t, modulus) == 1
            for h, j in product((-2, -1, 1, 2), repeat=2)
            if abs(h*t-j*s) < modulus]
    # Same actual modular pair frequency at both moduli means full axis.
    by_z = {}
    for q, k in rows:
        by_z.setdefault(k*pow(q, -1, modulus) % modulus, []).append((q,k))
    for grp in by_z.values():
        for (q,k),(qp,kp) in product(grp,repeat=2):
            B=k*qp-kp*q
            assert B%modulus==0
            if B==0:
                continue
            assert k and kp
            g=gcd(k,kp)
            d=abs(k)//g
            a=(1 if k>0 else -1)*kp//g
            assert gcd(a,d)==1 and d>0 and a*k==d*kp
            assert k%d==0 and kp//(k//d)==a
            assert (B//r)*pow(q*qp,-1,u)%u==0
            hits += 1
            negative += a<0
            if gcd(g,modulus)>1:
                nonunit_g+=1
                # Dividing the raw determinant need not preserve the lock.
                shortened += (B//g)%modulus!=0
assert hits>1000 and nonunit_g and shortened and negative

out=[F(-10),F(-10)]
for q,n,p in product(map(F,('.5624','.5625')),
                     map(F,('.28995','.29005')),
                     map(F,('.262265','.26306'))):
    sigma,f=q-p,n-p
    h=2*q+f-1
    assert h+f<n
    base=None
    for w in (F(0),f):
        e=h-(sigma+f)/2-2*w
        vals=(e+(w+2*h-n)/2,e+(w+F('.159')+h-n)/2)
        if w==0:
            base=vals
        else:
            assert all(y<x for x,y in zip(base,vals))
        out=[max(x,y) for x,y in zip(out,vals)]
assert out==list(map(F,('-.003465','-.0003575')))
print(f"{hits} full determinant matches ({nonunit_g} gcds meeting uR, "
      f"{shortened} divisions destroying the lock, {negative} signed ratios)")
print("16 correlated corners:",", ".join(f"{float(k):.7f}" for k in out))
