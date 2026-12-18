from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a, m):
    return pow(a, -1, m) if m > 1 else 0

def frac(x):
    return x % 1

def mu(n):
    d, out = 2, 1
    while d*d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0:
                return 0
            out = -out
        d += 1
    return -out if n > 1 else out

cnt_proj = cnt_spike = cnt_zero = cnt_count = cnt_mobius = 0

for p3, p4 in ((5,7), (7,5), (7,11), (11,7)):
    for d, z in product(range(2,14), (-11,-4,-1,1,3,13)):
        if gcd(d*z,p3*p4) != 1:
            continue
        for b3, b4 in product(range(-4,5), repeat=2):
            if not b3 or not b4 or b3 == b4:
                continue
            mu3, mu4 = F(1,p3-1), F(1,p4-1)
            f3 = [int((z+d*t*b3) % p3 == 0) for t in range(1,p3)]
            f4 = [int((z+d*t*b4) % p4 == 0) for t in range(1,p4)]
            assert sum(f3) == sum(f4) == 1
            for a, b in product(f3,f4):
                assert a*b == ((a-mu3)*(b-mu4)+mu3*b+mu4*a-mu3*mu4)
                cnt_proj += 1

for d, p in product(range(2,41), (43,47)):
    for kap, nu, C0 in product(range(1, d+1), (-9,-6,-3,-1,1,2,4,7), (-5,1,5)):
        if d % kap or abs(nu) >= d or gcd(C0,d) != 1:
            continue
        d1 = d//kap
        for q, z, delta in product((53,59,61,67,127), (-13,1,7), (-9,1,8)):
            if gcd(q,p*d) != 1:
                continue
            t0 = (-q*z*inv(d*kap*delta,p)) % p
            C = C0*nu*inv(q,d1)
            assert (d*kap*t0*delta+q*z) % p == 0 and t0
            for j in range(-5,6):
                v = d1*j+p*C
                assert frac(F(j*t0,p)) == frac(F(inv(d1,p)*v*t0,p))
                assert (v*q-p*C0*nu) % d1 == 0
                assert gcd(v,d1) == gcd(nu,d1)
                cnt_spike += 1
            if (p*C) % d1 == 0:
                assert nu % d1 == 0
                assert F(1,kap) <= F(abs(nu),d)
                if kap == 1:
                    raise AssertionError("zero on original 0<abs(nu)<d")
                cnt_zero += 1

for d1, nu, c, v in product(range(1,31), (-8,-6,-1,1,7), (-1,1,5), range(-40,41)):
    if not v or gcd(c,d1) != 1:
        continue
    g1 = gcd(nu,d1)
    hits = [q for q in range(-2*d1, 2*d1) if gcd(q,d1) == 1 and (v*q-c*nu) % d1 == 0]
    if gcd(v,d1) != g1:
        assert not hits
    else:
        assert len({q % (d1//g1) for q in hits}) == 1
        assert len(hits) <= 4*g1
    cnt_count += 1

for d, q, p0, ell in product(range(1,25), (5*7,11*13), (17,19), range(-40,41)):
    if not ell:
        continue
    ssum = sum(mu(s) for s in range(1,q*p0+1) if q*p0%s == ell%s == 0)
    ksum = sum(mu(k) for k in range(1,d+1) if d%k == ell%k == 0)
    assert ssum*ksum == int(gcd(ell,d*q*p0) == 1)
    cnt_mobius += 1

D = F
tup = lambda *x: tuple(map(D,x))
corners = []
for sigma, zn, qstar, B, bg, g, H in product(
    tup(".29989",".300185"), tup(".28995",".29005"),
    tup(".5624",".5625"), tup(".2899",".2903"),
    tup("0",".0054"), tup("0",".00275"), tup("0",".0230")):
    W = zn-g
    J0 = zn+sigma-qstar   # use G>=1; upper bound, not replacing actual J0
    for K in [sigma/2, zn+qstar+sigma-1]:
        X = K+bg+2*sigma-B-H
        ref = sigma-bg-2*g-B-H/2
        gains = [ref+(sigma-X)/2, ref+(J0-W)/2, ref-sigma/2]
        corners.append([*gains, X-sigma, W+sigma-X, W-X])

positions = list(zip(*corners))
mx = tuple(max(positions[i]) for i in range(3))
mn = tuple(min(positions[i]) for i in (3,4)) + (max(positions[5]),)
assert mx == tup("-.06990375","-.12082250","-.13980750")
assert mn[0] == F(".136535")
assert mn[1] == F(".118880")
assert mn[2] == F("-.146375")
print(f"projector={cnt_proj} AP-and-phase={cnt_spike} reduced-zero={cnt_zero} "
      f"gcd-fibers={cnt_count} unit-IE={cnt_mobius}")
print("corners:",len(corners), "linear:", *(f"{float(x):.8f}" for x in mx),
      "apertures:", *(f"{float(x):.8f}" for x in mn))
