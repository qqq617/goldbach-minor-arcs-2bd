#!/usr/bin/env python3
"""Exact clean lower-dual native, argument and zero-count exponents."""
from fractions import Fraction as F
from itertools import product

rows=[]
for s,g in product((147645,147655),(27200,28250)):
    U=F(1000000-g-s,2)
    z_min=g-4*s  # n' >= 1 in power-scale notation
    for z in (z_min,-4000):
        assert z<0 and U+F(z,2)>0
        for y in (F(0),U+F(z,2),F(10000000)):
            x=U+F(z,2)-y
            M=max(0,x)
            # Prefactor before the real integral; genuine first Bessel lambda^1/2.
            geo=-U-4*s+(z+2*s-2*g-y)+F(z,2)
            second=x if x<=0 else -x
            count=2*g+2*s+2*y+2*M-z
            relative=geo+second+count
            assert M*2+second==x
            assert relative==z
            # Cases with an exact corner product A. Both strict uniformly in y.
            single=g+2*s+y-count
            opposite=g+3*s-count
            assert single<=z-g
            assert opposite<=s-g-2*U
            assert max(single,opposite)<0
            native=F(relative,2)+1492
            assert native<0
            rows.append((native,single,opposite))
assert len(rows)==24 and max(x[0] for x in rows)==-508
print(len(rows),"lower-dual/argument corners; native maximum",
      max(x[0] for x in rows),"/1000000")
print("single/opposite profiled ceilings",max(x[1] for x in rows),
      max(x[2] for x in rows),"/1000000")
