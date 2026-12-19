"""Finite checks for exact conditional centers, signed reciprocity and powers."""
from fractions import Fraction as F
from itertools import product
from math import cos, gcd, pi


def phi(n):
    return sum(gcd(a, n) == 1 for a in range(1, n + 1))


relations = means = reciprocity = factorizations = 0
for ell, u, A in product(
    range(2, 10), (5, 7, 11, 13), (14, 34, 46, 68, 74, 88, 122, 154, 206)
):
    if gcd(A, u * ell) > 1 or gcd(u, ell) > 1:
        continue
    m0 = A * pow(u, -1, ell) % ell
    pl = phi(ell)
    for r, s in product((11, 13, 17, 19), (13, 17, 19, 23)):
        if gcd(A * u * ell, r * s) > 1:
            continue
        total = 0
        for z in range(r * s):
            m = m0 + ell * z
            q, n = (A - m * u) // ell, m * u
            dr = (r - 1) * ((n - A) % r == 0) - (gcd(n, r) == 1)
            ds = (s - 1) * ((n - A) % s == 0) - (gcd(n, s) == 1)
            assert dr * r == (r - 1) * (r * (q % r == 0) - 1) + (r * (m % r == 0) - 1)
            relations += 1
            lhs = pl * (r - 1) * ((n - A) % (ell * r) == 0) - (gcd(n, ell * r) == 1)
            rhs = ((n - A) % ell == 0) * pl * dr + (
                pl * ((n - A) % ell == 0) - (gcd(n, ell) == 1)
            ) * (gcd(n, r) == 1)
            assert lhs == rhs
            factorizations += 1
            total += dr * ds
        assert total == (r * (r - 2) * (r - 1) if r == s else 0)
        means += 1
        if r != s:
            modulus = ell * r * s
            m = A * pow(u, -1, modulus) % modulus
            for h in range(-12, 13):
                assert (h * m * u - A * h + h * A * pow(modulus, -1, u) * modulus) % (modulus * u) == 0
                reciprocity += 1

u = 17
right1 = [r for r in range(90, 125) if gcd(r, u) == 1]
right2 = [s for s in range(105, 142) if gcd(s, u) == 1]


def e_real(k):
    return cos(2 * pi * (k % u) / u)


for h in (1, 2, 3, 5, 8, 13, 16):
    x = [0] * u
    y = [0] * u
    for r in right1:
        x[pow(r, -1, u)] += r % 4 - 1
    for s in right2:
        y[pow(s, -1, u)] += s % 7 - 3
    raw = sum((r % 4 - 1) * (s % 7 - 3) * e_real(h * pow(r, -1, u) * pow(s, -1, u))
              for r in right1 for s in right2)
    pooled = sum(x[j] * y[k] * e_real(h * j * k) for j in range(u) for k in range(u))
    assert abs(raw - pooled) < 1e-7

corners = []
for y, d, pi_, eta in product(
    (F(".25995"), F(".26005")),
    (F(".199815"), F(".20006")),
    (F(".49995"), F(".5")),
    (F(".06245"), F(".0625")),
):
    p, r, m = d + eta, pi_ - d, 1 - y
    corners.append((p - y, r - y, p + r - m, p + 2*r - m, p + 2*r - m - y/2))

assert min(v[0] for v in corners) == F(".002215")
assert min(v[1] for v in corners) == F(".039840")
assert max(v[2] for v in corners) == F("-.177450")
assert max(v[3] for v in corners) == F(".122735")
assert max(v[4] for v in corners) == F("-.007290")
assert (relations, means, reciprocity, factorizations) == (310559, 1093, 20850, 310559)
print(relations, "unit identities;", means, "CRT means;", reciprocity,
      "signed reciprocity rows;", factorizations, "conditional centers;",
      7, "inverse-column poolings;", len(corners), "exact corners")
