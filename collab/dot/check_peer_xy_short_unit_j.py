#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
lam = Q(7,64)
ends = list(product(map(Q,(".40990",".41010")),map(Q,(".199815",".200060")),map(Q,(".169",".172660"))))
def exponent(n,s,h,j,k):
    f=2*n+2*s-1-h
    return k*f+h-n+j/2+max(Q(0),j+h-2*s)/2+lam*(3*s-f-j)
for j,want in ((".299","-.0005675"),(".295","-.00413")):
    # Exponent computation checks the box cover, allowing independent ends.
    got=max(exponent(n,s,h,Q(j),Q(1,2)) for n,s,h in ends)
    print(j,got,float(got))
    assert got == Q(want)
short=max(exponent(n,s,h,s,1) for n,s,h in ends)
assert short < Q("-.0511")
assert all(2*lam*(s+h)<h for _,s,h in ends)
print("short J<R max:",short,float(short))
