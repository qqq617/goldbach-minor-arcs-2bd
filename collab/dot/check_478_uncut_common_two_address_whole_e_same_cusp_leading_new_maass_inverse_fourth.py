#!/usr/bin/env python3
"""Exact inverse-P phase, local Hecke and exponent checks for the second L-new Maaß leading piece."""
from fractions import Fraction as F
from itertools import product
from math import gcd


phase_rows = 0
gauge_rows = 0
for D, P in [(43*47, 53*59), (37*67, 61*71), (97*131, 113*127)]:
    reps = []
    for sg, k in product((-1, 1), (-13, -7, -1, 1, 2, 6, 11)):
        assert gcd(k, P) == gcd(D, P) == 1
        a = (sg*k*pow(D, -1, P)) % P
        d = pow(D*a, -1, P)
        b = (D*a*d-1)//P
        assert D*a*d-P*b == 1
        reps.append((a, b, d))
        for ep, m in product((-1, 1), (1, 3, 31, D, P, D*P)):
            # n' and m need not be units at either level factor.
            assert F(ep*m*(d-sg*pow(k, -1, P)), P).denominator == 1
            assert F((-ep)*m*((-d) % P + d), P).denominator == 1
            phase_rows += 1
    for (a,b,d),(aa,bb,dd) in product(reps,reps):
        # W W'^{-1}: four integral entries and lower-left in DP Z.
        x = D*a*dd-b*P
        y = -a*bb+b*aa
        z = D*P*(dd-d)
        w = -P*bb+D*d*aa
        assert x*w-y*z == 1 and z%(D*P) == 0
        gauge_rows += 1

hecke_rows = 0
for ramified,i,j in product((False,True), range(8), range(8)):
    lam=[F(1), F(1,3)]
    for _ in range(2, 15):
        lam.append(lam[1]*lam[-1]-(0 if ramified else lam[-2]))
    assert lam[i]*lam[j] == sum(lam[i+j-2*k] for k in range(1 if ramified else min(i,j)+1))
    hecke_rows += 1

th = F(7,64)
corners = list(product((147645,147655), (27200,28250)))
regular = []
exception = []
dyad_rows = 0
for s,g in corners:
    V = g+2*s
    P = 2*s
    L = 4*s
    A = 1000000
    assert P-g > 0 and P < V and 2*V-L == 2*g
    assert 8*s-A > 0 and 4*s>A/2
    # Inverse Hankel factor (V-M)^theta is applied in log coordinates.
    # Endpoints of all affine segments of the true coefficient cap.
    for M in (0, P-g, P, V):
        cap = F(min(M,max(0,M-P)+P-g),2)
        assert cap + th*(V-M) <= s
        dyad_rows += 1
    reg = F(7*s-A,2)+th*A/2-75000
    sat = 8*s-A
    x = -83000
    exc = F(7*s-A,2)+th*A/2+x+th*max(0,-4*x-sat)/2
    assert -4*x > sat
    assert 1-2*th > 0   # both sides of saturation increase with x
    assert F(1,2)-th > 0 and F(1,2)-2*th>0
    regular.append(256*(1492+reg/2))
    exception.append(256*(1492+exc/2))
assert max(regular) == -68608
assert max(exception) == -37288
assert all(x.denominator == 1 and x < 0 for x in regular+exception)
print(phase_rows, "signed inverse residues;", gauge_rows,"gauge pairs;", hecke_rows,
      "Hecke prime recurrences;", dyad_rows, "short dyad endpoints; exact native max",
      max(regular), max(exception), "/ 256000000.")
