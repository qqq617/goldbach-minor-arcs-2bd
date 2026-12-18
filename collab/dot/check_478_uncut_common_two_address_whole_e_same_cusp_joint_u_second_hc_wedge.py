#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
M=1_000_000
corners=[(F(s,M),F(g,M)) for s,g in product((147645,147655),(27200,28250))]
rows=[(0,1,17400,F(-6075,10*M)),(1,1,91300,F(-680,M)),
      (0,2,34600,F(-5075,10*M)),(1,2,182000,F(-380,M))]
for chi,d,c,want in rows:
    E=max(((7+chi)*s-1)/2-F(c,d*M) for s,g in corners)
    assert E==want and E<0,(chi,d,E,want)
    print(chi,d,c,E)
for s,g in corners:
    assert 3*s-F(350000,M)>F(91300,M)
    for i in (0,1):
        for root in (0,1):
            q=(4+i+root)*s
            assert max(3*s,g+(2+i)*s)+root*s/2<q
print("Exact strict spectral wedges and native length floors.")
