#!/usr/bin/env python3
"""Exact native exponent endpoints; two-Poisson selected options only."""
from fractions import Fraction as F
from itertools import product
M = 1_000_000
corners = list(product((F(147645,M), F(147655,M)),
                       (F(27200,M), F(28250,M))))
# root: s-root branch; i: r residue; ep: extra s in s-full
# chi: actual exterior character mass/floor; j=0: holo/continuous only.
rows = [
    (0,0,1,0,3,215000,F(-193600,384*M)),
    (0,1,0,0,2,326000,F(-154240,256*M)),
    (0,1,1,0,3,329000,F(-186880,384*M)),
    (1,1,0,0,3,329000,F(-186880,384*M)),
    (1,1,0,1,4,218000,F(-323360,512*M)),
    (0,0,0,0,0,287000,F(-1232,128*M//100)),
    (0,1,0,0,0,435000,F(-79,100000)),
    (1,0,0,0,0,287000,F(-1232,128*M//100)),
    (1,1,0,0,0,435000,F(-79,100000)),
    (1,0,0,1,0,139000,F(-1135,M)),
    (1,1,0,1,0,287000,F(-1232,128*M//100)),
]
for root,i,ep,chi,j,cap,want in rows:
    v=F(cap,M)
    powers=[]
    for s,g in corners:
        u=(1-s-g)/2
        q=(4+i+ep+root)*s
        zz=(v-(2+i)*s-g)/2   # K <= S^3
        assert zz < (F(-53700,M) if j else F(-17000,M))
        E=2*s-g-u+(v-i*s+chi*s)/2
        if j:
            E += F(7,64*j)+max(0,j*v+chi*s/2-q)/(2*j)
            if not root and j==2:
                assert (10*s-1)/4 > (s+g)/2
            if not root:
                assert F(14*(j-1),64*j)<F(1,2*j)
            else:
                assert (9*s-1-2*g)/3>g/2
        else:
            assert max(v,3*s)+chi*s/2<q
        powers.append(E)
    assert max(powers)==want,(root,i,ep,chi,j,max(powers),want)
    print(root,i,ep,chi,j,cap, max(powers),float(max(powers)))
print("All strict exact corners.")
