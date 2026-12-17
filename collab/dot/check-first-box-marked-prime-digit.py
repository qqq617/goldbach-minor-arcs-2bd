from fractions import Fraction as Q
from itertools import product
from math import gcd

primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,
          67,71,73,79,83,89,97,101,103,107,109,113,127,131]

def ds(n):
    return [d for d in range(1,n+1) if n%d == 0]

caps, images, sign_phases = 0, 0, 0
for u,r,A in product(primes[16:21],primes[26:29],[1,2,11]):
    assert gcd(u*r,A) == 1
    c = u*r
    found = {}
    for d in primes[8:21]:
        if d >= u:
            continue
        for v in ds(u-d):
            gp = (u-d)//v
            # A positive chart matching the strict size in the theorem.
            if gp >= d or v >= u:
                continue
            x = A*gp*pow(d,-1,c)%c
            assert x != 0
            if x in found:
                assert found[x] == (gp,d)
            found[x] = (gp,d)
            images += 1
            for b in ds(gp):
                g = gp//b
                ell = b*v
                for j in [-5,-3,-1,1,3,5]:
                    k = b*j
                    assert ell*g == u-d and ell//b == v and k//b == j
                    assert Q(k,ell) == Q(j,v)
                    assert b == gp//g and gp%b == 0
                    caps += 1
                    for p in primes[23:29]:
                        if p == r:
                            continue
                        assert ((A*g*k - A*gp*j)*pow(d*p,-1,c))%c == 0
                        sign_phases += 1

Z0,Z1,S0,S1,PI0,PI1,A0,A1,D0,D1,E0,E1 = map(
    Q,[".28995",".29005",".29989",".300185",".49995",".5","0",
       ".00262",".199815",".20006",".06245",".0625"])
corner_h = []
cost_s, cost_n = [], []
for z,s,pi,a,d,e in product([Z0,Z1],[S0,S1],[PI0,PI1],[A0,A1],
                              [D0,D1],[E0,E1]):
    h = z+s+pi+a-1
    corner_h.append(h)
    cost_s.append(2*h-s)
    cost_n.append(2*h-z)
    assert 0 < h < min(z,s)
    assert z < 2*s
    assert z-d-a <= Q(".090235") < min(z,s)
    assert 0 < d+a < z and e-a >= Q(".05983")
assert min(corner_h) == Q(".08979")
assert max(corner_h) == Q(".092855")
assert max(cost_s) == Q("-.114475")
assert max(cost_n) == Q("-.104340")
assert max(cost_n)/4 == Q("-.026085")
assert (Z1+2*S1+2*PI1-2)/4 == Q("-.027395")
assert D0 > Q(".152735") and E0-A1 > Q(".0271")
assert 2*D0 > D1+E1 and Q(".068") > E1
print(f"{caps} exact digit quotient checks, {images} projective images, "
      f"{sign_phases} exact nonzero-digit phases, {len(corner_h)} rational corners passed")
