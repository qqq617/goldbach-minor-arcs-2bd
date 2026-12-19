"""Finite conventions and exact enclosing corners for the large-xi-gcd comparator."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def divisors(n):
    return [j for j in range(1, n+1) if n % j == 0]

def mu(n):
    sign = 1
    for p in range(2, n+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            sign = -sign
        if n == 1:
            break
    return sign

def phase(a, d):
    return F(a, d) % 1

def inv(a, d):
    return pow(a, -1, d) if d > 1 else 0

phase_count = unit_count = f_count = ram_count = 0
for d in range(2, 42):
    for xi in range(-d-2, d+3):
        if not xi:
            continue
        a = gcd(xi, d)
        for nu in range(-8, 9):
            if not nu:
                continue
            c = gcd(nu, d//a)
            m = d//(a*c)
            assert m*a*c == d
            assert gcd(xi//a, c*m) == gcd(nu//c, m) == 1
            unit_count += 1
            for Q in (1, 5, 11, 17, -7):
                if gcd(Q, d) > 1:
                    continue
                assert phase(xi*nu*inv(Q, d), d) == phase((xi//a)*(nu//c)*inv(Q, m), m)
                phase_count += 1
            for f in divisors(d):
                if not mu(f):
                    continue
                h = gcd(f, c*m)
                u = f//h
                assert (c*m) % h == a % u == xi % u == 0 and gcd(u,c*m)==1
                f_count += 1
            z=(xi//a)*(nu//c)
            ram=sum(g*mu(m//g) for g in divisors(gcd(m,z)))
            assert ram==mu(m)
            ram_count += 1

count_lattice = 0
for D,R,X,u in product((1,3,5,15,35),(1,3,7,10),(1,4,9,14),(1,2,4,9)):
    for slope in range(D):
        pts = [(r,x) for r in range(-R,R+1) for x in range(-(X//u),X//u+1)
               if x and gcd(r,u*x)==1 and (r-slope*x)%D==0]
        assert len(pts) <= 16*(1+F(R*X,u*D))
        for i,(r,x) in enumerate(pts):
            assert gcd(r,x)==1
            for rr,xx in pts[:i]:
                assert (r*xx-rr*x)%D == 0
                if r*xx==rr*x:
                    assert (r,x)==(-rr,-xx)
        count_lattice += 1

s=F('.300185'); B=F('.289900'); lmax=F('.1500925'); lmin=F('.14745')
nmin=F('.289950'); nmax=F('.290050'); Jmin=F('.027340')
H=F('.0085'); f=F('.1340')
b0=s-B+lmax/2-nmin/4
b1=H/2+lmax-f/2-nmin/4
b2=s-B-lmin/2+nmax/4
assert (b0,b1,b2)==tuple(map(F,('.01284375','.014855','.0090725')))
assert tuple(x-Jmin/4 for x in (b0,b1,b2))==tuple(map(F,('.00600875','.008020','.0022375')))
for cutoff, jextra, expected in (('.0820',F(0),'-.005645'),
                                  ('.0545',Jmin/4,'-.005605')):
    l=F(cutoff)
    largest=max(b0-l/4-jextra,b1-l/4-jextra,b2-3*l/4-jextra)
    assert largest==F(expected) and largest<F('-.0054')
assert s-B+lmax/2-nmin/2==F('-.05964375')
print('exact reduced phase/unit/f/Ramanujan/lattice checks:',
      phase_count,unit_count,f_count,ram_count,count_lattice)
