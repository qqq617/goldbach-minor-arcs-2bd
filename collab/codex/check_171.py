"""Finite checks for 171. No numerical test of the GRH estimates."""

from fractions import Fraction as F
from math import gcd, isqrt


def mu(n):
    sign = 1
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
    return -sign if n > 1 else sign


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def ram(q, m):
    return sum(d * mu(q // d) for d in divisors(gcd(q, m)))


identities = 0
for U in range(2, 13):
    b = next(n for n in range(U + 1, 2 * U + 2) if len(divisors(n)) == 2)
    weights = {b * s: -sum(F(mu(e), e * b) for e in range(s, U + 1, s))
               for s in range(1, U + 1)}
    for m in range(1, 121):
        T = -sum(mu(e) for e in divisors(m) if e <= U)
        assert sum(c * ram(q, m) for q, c in weights.items()) == T * (int(m % b == 0) - F(1, b))
        for cutoff in (b, b * U // 2, b * U):
            beta = {}
            for q, c in weights.items():
                if q <= cutoff:
                    for j in divisors(q):
                        beta[j] = beta.get(j, 0) + c * j * mu(q // j)
            assert sum(c * ram(q, m) for q, c in weights.items() if q <= cutoff) == sum(
                c for j, c in beta.items() if m % j == 0)
            identities += 1

congruences = 0
for q in range(12, 81):
    for d in range(1, 12):
        v = gcd(q, d)
        for k in range(-10, 11):
            if k:
                assert sum((d * h - k) % q == 0 for h in range(q)) == (v if k % v == 0 else 0)
                congruences += 1

for kappa in (F(1, 8), F(15, 64), F(249, 1000)):
    eps = (F(1, 2) - 2 * kappa) / 6
    assert F(1, 2) / 3 - 2 * kappa / 3 - eps > 0
    assert max(F(9, 16) + kappa, F(11, 16) + 5 * kappa / 6 - eps,
               F(13, 16) - 2 * kappa / 3 - eps, 1 - 3 * eps / 2) < 1

print(f"{identities} spectrum/cutoff checks, {congruences} congruence checks, 3 exponent checks passed")
