from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a, mod):
    return pow(a % mod, -1, mod)

def crt(x, u, y, r):
    return (x + u * (((y - x) * inv(u, r)) % r)) % (u * r)

phase_checks = 0
principal_checks = 0
for u, r, p, q, A in product((8, 9, 10, 11, 12, 15), (17, 19, 23),
                             (29, 31, 37), (41, 43), (9, 40, 70)):
    if gcd(A, r) != 1:
        continue
    c = u * r
    for ell, g in product(range(1, 7), range(1, 5)):
        d = u - ell * g
        if d < 1 or gcd(ell, u) != 1:
            continue
        X = crt((-A * inv(ell, u)) % u, u, (A * g * inv(d, r)) % r, r)
        for a, b in product((-3, -2, -1, 1, 2, 3), repeat=2):
            mu = (a * inv(p, c) - b * inv(q, c)) % c
            t, nu = mu % u, mu % r
            s = (X * mu) % c
            assert s == (-A * mu * inv(ell, c)
                         + u * A * nu * inv(ell * d, r)) % c
            assert s == (-r * A * t * inv(r * ell, u)
                         + u * A * g * nu * inv(u * d, r)) % c
            if nu == 0:
                n = a * q - b * p
                assert n and n % r == 0
                assert s == (-r * A * (n // r) * inv(ell * p * q, u)) % c
                principal_checks += 1
            phase_checks += 1

injection_checks = 0
bucket_checks = 0
for u, r, A, g in product((8, 9, 10, 11, 12, 15, 16), (17, 19, 23, 29),
                           (12, 27, 35, 72), (1, 2, 3, 4)):
    if gcd(A, r) != 1:
        continue
    reps = [ell for ell in range(1, r) if u - g * ell > 0 and gcd(ell, u) == 1]
    zx = [A * g * inv(u * (u - g * ell), r) % r for ell in reps]
    assert len(zx) == len(set(zx))
    injection_checks += len(zx)
    c = u * r
    primes = (31, 37, 41, 43)
    digits = (-2, -1, 1, 2)
    fractions = [(p, a, a * inv(p, c) % c) for p, a in product(primes, digits)]
    if 2 * max(map(abs, digits)) * max(primes) < c:
        assert len({x for p, a, x in fractions}) == len(fractions)
    ctr = Counter((x - y) % c for p, a, x in fractions for q, b, y in fractions
                  if p != q)
    assert max(ctr.values(), default=0) <= len(fractions)
    for p, a, b, t in product(primes, digits, digits, range(u)):
        coeff = (a * inv(p, u) - t) % u
        G = gcd(coeff, u)
        qs = [q for q in range(20, 50) if (coeff * q - b) % u == 0]
        if qs:
            assert b % G == 0
            assert len(set(q % (u // G) for q in qs)) == 1
        bucket_checks += 1

corners = product((F(".28995"), F(".29005")), (F(".29989"), F(".300185")),
                  (F(".5624"), F(".5625")))
values = []
for z, s, q0 in corners:
    f, h, p0 = z + s - q0, z + s + q0 - 1, q0 - s
    row = (h-s, f+2*h-z/2-s, 2*h-s-f/2, 3*h/2-(z+p0)/2, h-q0/2)
    assert f+s/2 < z
    assert h+s < z+s
    assert row[3] == z+2*s+q0-F("1.5")
    values.append(row)
mx = tuple(map(max, zip(*values)))
assert mx == tuple(map(F, ("-.147450", "-.112005", "-.0085825", "-.047080",
                          "-.128515"))), mx
assert mx[2] + F(".0084") < 0
assert mx[3] + F(".0469") < 0
assert mx[4] + F(".1283") < 0
print("phase", phase_checks, "principal", principal_checks,
      "injection", injection_checks, "bucket", bucket_checks)
print("max", tuple(float(x) for x in mx))
