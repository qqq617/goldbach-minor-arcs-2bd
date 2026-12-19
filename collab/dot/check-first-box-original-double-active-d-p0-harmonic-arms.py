"""Finite checks of the exact reduced harmonic identities and closed corners."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd


@lru_cache(None)
def phi(n):
    return sum(gcd(x,n) == 1 for x in range(1,n+1))


ie = conversion = hit = phase = mean = 0
for D, p, V, j, A, n in product((7,11), (3,5), (13,17), (1,2,4),
                                  (1,29,31,43), range(1,97)):
    if gcd(A,D*p*V*j)>1 or gcd(n,D*p*j)>1:
        continue
    vj = V*j
    scale = phi(j)*(D-1)*(p-1)*(V-1)

    def scaled_D(b):
        return scale*((A-n)%b==0) - (scale//phi(b))*(gcd(n,b)==1)

    main = (phi(j)*(V-1)*((D-1)*((A-n)%(V*D)==0)-1)
             *((p-1)*((A-n)%(V*p)==0)-1) if (A-n)%vj==0 else 0)
    assert (D-1)*(p-1)*scaled_D(vj*D*p) == (
        (D-1)*(p-1)*main+(D-1)*scaled_D(vj*D)+(p-1)*scaled_D(vj*p)-scaled_D(vj)
    )
    ie += 1

for ell, V, U, A, m in product(range(1,12),(13,17),(5,7,11),(1,19,23),range(-19,38)):
    if gcd(A*U,ell*V)>1 or gcd(ell,V)>1:
        continue
    n = m*U
    f = phi(ell)
    a = (A-n)%ell==0
    both = (A-n)%(ell*V)==0
    unit = gcd(m,ell)==1
    assert V*((V-1)*f*both - unit*(m%V != 0)) == (
        f*(V-1)*(V*both-a)+(V-1)*(f*a-unit)+unit*(V*(m%V==0)-1)
    )
    conversion += 1

pairs = ((11,7),(13,7),(17,7),(17,11),(19,13),(19,11),(23,19),(23,11),(29,11))
for ell, (u,d), s, r, A in product(range(2,22),pairs,(31,37),(37,41),(1,43,53,67)):
    if (u-d)%ell or s==r or gcd(u*d*s*r,ell)>1 or gcd(A,u*d*s*r*ell)>1:
        continue
    g = (u-d)//ell
    i = pow(d*s,-1,u*r)
    num = A*(1+ell*g*s*i)
    assert num%u==0
    m = num//u
    B = ell*r*s
    assert (m*u-A)%(ell*s)==(m*d-A)%(ell*r)==0
    hit += 1
    for h in range(-11,12):
        assert (h*m*u - A*h - h*A*g*i*ell*s)%(u*B)==0
        phase += 1
    a0 = A*pow(u,-1,ell)%ell
    val = 0
    for z in range(r*s):
        m = a0+ell*z
        val += (s*((A-m*u)%(ell*s)==0)-1)*(r*((A-m*d)%(ell*r)==0)-1)
    assert val==0
    mean += 1

corners = []
for y,d,pi_,a in product((F(".25995"),F(".26005")), (F(".199815"),F(".20006")),
                         (F(".49995"),F(".5")), (F(0),F(".00262"))):
    pl,r,m = d+a,pi_-d,1-y
    f,h = y-pl,pl+2*r-m
    corners.append((f,pl+r-m,h,h-y/2,r+h-2*y,h/2-r/4))
assert min(row[0] for row in corners)==F(".057270")
assert max(row[1] for row in corners)==F("-.237330")
assert min(row[2] for row in corners)==F(".059790")
assert max(row[2] for row in corners)==F(".062855")
assert max(row[3] for row in corners)==F("-.067170")
assert max(row[4] for row in corners)==F("-.156960")
assert max(row[5] for row in corners)==F("-.04361875")

short_corners = []
for x,d,pi_,eta in product((F(".14995"),F(".15005")), (F(".199815"),F(".20006")),
                           (F(".49995"),F(".5")), (F(".06245"),F(".0625"))):
    short_corners.append((eta-x,eta+2*(pi_-d)-(1-x)))
assert max(row[0] for row in short_corners)==F("-.087450")
assert max(row[1] for row in short_corners)==F("-.187080")
assert (ie,conversion,hit,phase,mean)==(3960,9918,348,8004,348)
print(ie,"full-totient inclusions;",conversion,"reduced centers;",hit,"CRT hits;",
      phase,"signed phases;",mean,"vanishing complete means;",len(corners)+len(short_corners),"exact corners")
