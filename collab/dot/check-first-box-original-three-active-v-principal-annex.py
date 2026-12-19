"""Finite full-center and true V-hole checks for the V-principal annex."""
from fractions import Fraction as F
from itertools import product
from math import gcd

rows = holes = quotient_rows = 0
for D,p,V,j,A,n in product((7,11),(3,5),(13,17),(1,2,4),(1,71,221,391),range(1,105)):
    if gcd(A,D*p*V*j)>1 or gcd(n,D*p*j)>1:
        continue
    jt = sum(gcd(a,j)==1 for a in range(1,j+1))
    unit = gcd(n,V)==1
    hit = (A-n)%j==0
    d = (D-1)*((A-n)%D==0)-1
    r = (p-1)*((A-n)%p==0)-1

    def centered(b,ph_b):
        return ph_b*((A-n)%b==0)-1

    lhs = jt*hit*d*r*unit
    rhs = unit * (centered(D*p*j,jt*(D-1)*(p-1))-centered(D*j,jt*(D-1))
                  -centered(p*j,jt*(p-1))+centered(j,jt))
    assert lhs==rhs
    rows += 1
    holes += not unit
    if (A-n)%V==0:
        q=(A-n)//V
        assert ((A-n)%D==0)==(q%D==0)
        assert ((A-n)%p==0)==(q%p==0)
        quotient_rows += 1

corners = [(d+eta-z,d+eta-(1-z))
    for d,eta,z in product((F(".199815"),F(".20006")),(F(".06245"),F(".0625")),(F(".28995"),F(".29005")))]
assert max(v[0] for v in corners)==F("-.027390")
assert max(v[1] for v in corners)==F("-.447390")
assert (rows,holes,quotient_rows)==(2720,200,228)
print(rows,"exact inclusion rows including",holes,"V-holes;",quotient_rows,"quotients;",len(corners),"corners")
