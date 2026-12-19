#!/usr/bin/env python3
"""Exact endpoint and reduced AP checks for the independent integer projection."""
from fractions import Fraction as F
from math import gcd

m = F(".699850")
x = F(".150050")
c = F(".562500")
t = F(".650000")
assert t-m == -F(".049850")
assert t/2+2*x-m == -F(".074750")
assert x/t < F(".232000") < F(1,4)
assert m-c == F(".137350")
rows = 0
for A in (60,210,1050,4096):
    for T in range(2,32):
        for L in (1,2,3,5,11,17):
            U=T*L
            g=gcd(A,U)
            assert gcd(A//g,U//g)==1
            for mp in range(1,20):
                n = A-U*mp
                if n <= 0:
                    continue
                assert n%g == 0 and (n//g-A//g)%(U//g)==0
                for right in (3,7,11,12,13,14,19,21):
                    if gcd(A,right)==1:
                        assert (n%right==0)==((n//g)%right==0)
                        if gcd(U,right)>1:
                            assert n%right != 0 and gcd(U*mp,right)>1
                rows += 1
print(f"checked four exact arch corners and {rows} reduced integer carrier rows")
