#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import factorial, gcd

# Check the coefficient in the J and I power series after taking out the
# leading (z/2)^nu/Gamma(1+nu). Use rational exceptional orders on both arms.
series = 0
for nu,j in product((F(-7,32), F(-1,16), F(0), F(1,16), F(7,32)),range(16)):
    den = F(factorial(j))
    for jj in range(1,j+1):
        den *= nu+jj
    J,I = F((-1)**j)/den, F(1)/den
    assert (J-I == 0) == (j%2 == 0)
    assert J-I == (F(0) if j%2==0 else -2*I)
    series += 1

# Nonzero digit reflection, true normalized offset and shortening signs.
rows=0
for q1,q2,h1,h2,u,w in product(
    (35,55), (39,91), range(-4,5),range(-4,5),(7,11),(101,103)):
    if gcd(q1,q2)!=1 or not h1 or not h2 or gcd(h1,q1)*gcd(h2,q2)!=1:
        continue
    n=h1*q2-h2*q1
    if not n:
        continue
    a,b=F(h1,u*q1),F(h2,u*q2)
    assert a-b==F(n,u*q1*q2)
    for sign in (-1,1):
        assert F(sign*n,u*q1*q2*w)==sign*(a-b)/w
        assert F(h2,5)==F(q2,q1)*F(h1,5)-F(sign*n,5*q1)*sign
    for A,d2 in product((102,115,126),(6,7,11,15)):
        if A*n % d2:
            continue
        An=gcd(A,d2)
        dn=d2//An
        assert n%dn==0
        assert A*n//d2==(A//An)*(n//dn)
        assert -A*n//d2==(A//An)*(-n//dn)
    rows+=1

theta=F(7,64)
high,low=[],[]
for U,V,d,p,e in product(*[tuple(map(F,r)) for r in [
    ('0.14995','0.15005'),('0.25995','0.26005'),('0.199815','0.20006'),
    ('0.49995','0.50000'),('0.06245','0.06250')]]):
    N=U+V
    B=p+e-d
    J=1-N-B
    H=2*d-J
    f=N-B
    base=2*d+H+f/2-N
    assert 4*d>F(1,2)
    assert H>F('.158')
    assert F(1,2)-theta>0 and 1-theta>0
    high.append(base+f/2+H/2-(2-theta)*F('.158'))
    low.append(base+f/2-(F(3,2)-theta)*H)
assert max(high)==F('-.002048750')
assert max(low)==F('-.029548125')
print(f"{series} normalized J/I coefficients, {rows} digit rows, {len(high)} corners")
print(f"high Y {float(max(high)):.9f}; small Y {float(max(low)):.9f}")
