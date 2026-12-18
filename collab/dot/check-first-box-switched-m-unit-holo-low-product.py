#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import factorial

high=[]
for U,V,d,p,e in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006'),
    ('0.49995','0.50000'),('0.06245','0.06250')]]):
    N=U+V
    B=p+e-d
    J=1-N-B
    H=2*d-J
    f=N-B
    K0,Y0=f+2*d,H+2*d
    assert max(K0,Y0)<4*d
    high.append(2*d+H+f/2-N)
assert max(high)==F('.186510')
assert max(high)-F('.188')==F('-.001490')

# Dyadic exponent normalization, x=A^-xi and y=A^-eta. When eta>=H,
# xi+(eta+H)/2>=c implies xi+eta>=c and supplies the tested factor in (1).
tests=0
for xi,eta,H in product(map(F,('0','.01','.06','.188','.43')),
                        map(F,('0','.1','.1725','.188','.23','.57')),
                        map(F,('.1723','.1725','.1727'))):
    cond=xi+(eta if eta<=H else (eta+H)/2)
    if cond>=F('.188'):
        assert xi+eta>=F('.188')
    if xi>=F('.188'):
        assert cond>=F('.188')
    tests+=1

# Leading power and coefficient of the even weight Bessel series; include weight two.
for ell in range(2,42,2):
    assert ell-1>=1
    lead=F(1,2**(ell-1)*factorial(ell-1))
    if ell==2:
        assert lead==F(1,2)
print(f"{len(high)} corners, {tests} exponent cases, 20 even leading powers")
print(f"baseline {float(max(high)):.6f}; cutoff {float(max(high)-F('.188')):.6f}")
