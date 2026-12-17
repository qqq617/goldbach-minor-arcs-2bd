#!/usr/bin/env python3
"""Finite CRT and rational endpoint checks; not an analytic fourth-moment proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def inv(a, m):
    return 0 if m == 1 else pow(a, -1, m)


def divisors(n):
    return [j for j in range(1, n + 1) if n % j == 0]


def split_support(b, m):
    b1 = b
    while gcd(b1, m) > 1:
        b1 //= gcd(b1, m)
    return b // b1, b1


def check_crt():
    cells = 0
    split = [0, 0, 0, 0]
    cross_d = cross_s = cross_R = nontrivial_rho = 0
    # A may vary with the whole context, but is fixed while inspecting the s-fibre.
    for u in range(2, 18):
        for d in range(1, u):
            if gcd(u, d) != 1:
                continue
            for L0 in divisors(u - d):
                delta = 1 if L0 % 2 else 2
                ell = L0 // delta
                gp = (u - d) // L0
                for b in range(1, 13):
                    if gcd(b, L0) != 1:
                        continue
                    B = b * u
                    for R in range(1, 11):
                        if gcd(R, b * d) != 1:
                            continue
                        c = B * R
                        b0, b1 = split_support(b, u * R)
                        assert b0 * b1 == b
                        assert gcd(b1, b0 * u * R) == 1
                        w = (b1 * inv(b1 * d, b0 * u * R)) % c
                        assert w % b1 == 0
                        assert (w * d - 1) % (b0 * u * R) == 0
                        for A in (1, 5, 17):
                            if gcd(A, c * d * L0) != 1:
                                continue
                            const = xcommon = None
                            for s in range(1, 12):
                                if gcd(s, c * A) != 1:
                                    continue
                                period = L0 * s * R
                                i = (w * inv(s, c)) % c
                                assert (d * s * i - 1) % (u * R) == 0
                                nr = A * (1 + L0 * gp * s * i)
                                assert nr % u == 0
                                vp = nr // u
                                assert (vp * u - A) % (L0 * s) == 0
                                assert (vp * d - A) % (L0 * R) == 0
                                jj0 = (-vp * inv(L0 * R, b)) % b
                                j = (jj0 * inv(s, b)) % b
                                assert (vp + period * j) % b == 0
                                m = (vp + period * j) // b
                                assert (m * b * u - A) % (L0 * s) == 0
                                assert (m * b * d - A) % (L0 * R) == 0
                                x = (A * gp * w + u * R * jj0) % c
                                if const is None:
                                    const, xcommon = vp % b, x
                                assert (vp % b, x) == (const, xcommon)
                                for h in (-3, -1, 0, 1, 4):
                                    phase = F(h * m, period) - F(A * h, B * period)
                                    phase -= F(h * x * inv(s, c), c)
                                    assert phase.denominator == 1
                                assert (x * d - A * gp) % (u * R) == 0
                                rho = gcd(c, x)
                                assert (b * gcd(gp, R)) % rho == 0
                                assert (b * gp) % rho == 0
                                assert R % (rho // gcd(rho, b)) == 0
                                assert gcd(gp, d) == 1
                                if b == 1:
                                    split[0] += 1
                                elif b0 == 1:
                                    split[1] += 1
                                elif b1 == 1:
                                    split[2] += 1
                                else:
                                    split[3] += 1
                                cross_d += gcd(b, d) > 1
                                cross_s += gcd(d, s) > 1
                                cross_R += gcd(u, R) > 1
                                nontrivial_rho += rho > 1
                                cells += 1
    assert min(*split, cross_d, cross_s, cross_R, nontrivial_rho) > 0
    return cells, split, (cross_d, cross_s, cross_R, nontrivial_rho)


def check_corners():
    axes = [
        ("0.25995", "0.26005"),
        ("0.5624", "0.5625"),
        ("0.262265", "0.26306"),
        ("0.003200", "0.027200"),
    ]
    rows = []
    for y, q, p, w in product(*(tuple(map(F, a)) for a in axes)):
        n = y + w
        f = n - p
        h = 2 * q + f - 1
        s = q - p
        rows.append((f, 2 * h - s, 3 * h - 2 * n))
    bounds = min(r[0] for r in rows), max(r[1] for r in rows), max(r[2] for r in rows)
    assert bounds == (F(".000090"), F("-.000265"), F("-.124545"))
    return len(rows), bounds


if __name__ == "__main__":
    print("CRT, four lift patterns, (b,d),(d,s),(u,R),rho edges:", check_crt())
    print("exact corners:", check_corners())
