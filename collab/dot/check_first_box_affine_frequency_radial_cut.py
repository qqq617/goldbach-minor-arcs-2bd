"""Affine-radial divisor and t-lock plus exact first-box exponent corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random

rng = Random(20261216)
right = (13, 17, 19, 23)
D = prod(right)
def local(p, c, z):
    if not c % p:
        return 0  # affine local table zero at origin and infinity
    return (z*pow(c, -1, p) % p) - (p-1)//2
def table(c, z):
    return prod(local(p, c, z) for p in right)
tests = 0
for _ in range(10_000):
    u = rng.choice((5, 7, 11))
    b = rng.randrange(-10**5, 10**5) or 1
    x = u*rng.randrange(-10**5, 10**5)+rng.randrange(1, u)
    rho = gcd(u*b, x)
    c, z = u*b//rho, x//rho
    assert b % rho == c % u == 0
    assert gcd(c, z) == 1 and z % u != 0 and c
    assert table(u*b, x) == (table(c, z) if gcd(rho, D) == 1 else 0)
    for v in range(-8, 9):
        assert z+c*v != 0
    h, A, t, m = [rng.randrange(1, u) for i in range(4)]
    cls = (A*m*t)*pow(h*z, -1, u) % u
    assert (h*x-A*m*t) % u == 0 if rho % u == cls else (h*x-A*m*t) % u != 0
    R = rng.randrange(1, 300)
    possible = [r for r in range(R, 2*R) if (h*r*z-A*m*t) % u == 0]
    assert all(r % u == cls for r in possible) and len(possible) <= 1+R/u
    tests += 1

floors, caps = [F(-2)]*4, [F(-2)]*2
gc, m0, r0, delta2 = map(F, ('.2895', '.0212', '.162', '.005'))
for z, s, q in product(map(F, ('.28995', '.29005')), map(F, ('.29989', '.300185')),
                       map(F, ('.5624', '.5625'))):
    v = 1-z-q
    vals = (delta2+m0+z-2*r0, delta2+m0-r0, delta2+2*s-z-2*gc-v,
            delta2+3*s-2*z-gc-v)
    floors = [max(a, b) for a, b in zip(floors, vals)]
    caps = [max(caps[0], 2*s-2*z-v), max(caps[1], 2*F('.0025')-v)]
assert floors == list(map(F, ('-.00775', '-.1358', '-.41113', '-.111395')))
assert max(caps) < 0
print(f'{tests} projective radial rescalings / nonzero locks / short congruence audits')
print('Worst two volume and two completion exponents: '+', '.join(str(float(a)) for a in floors))
