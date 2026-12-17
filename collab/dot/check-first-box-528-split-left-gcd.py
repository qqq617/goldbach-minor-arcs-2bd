#!/usr/bin/env python3
"""Exact local projection and corner ledger for the split-gcd Type II chart."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def check_projection():
    classes = 0
    phases = 0
    for b in range(1, 14):
        for g in range(1, 6):
            for s in range(1, 18):
                for sp in range(1, 18):
                    if (s - sp) % (b * g):
                        continue
                    for h in range(-6, 7):
                        for hp in range(-6, 7):
                            if (h - hp) % b == 0:
                                assert (h * sp - hp * s) % b == 0
                            # Class average zero/one by exact root-of-unity
                            # coefficient buckets; no floating complex comparison.
                            buckets = [0] * b
                            for theta in range(b):
                                buckets[(theta * (h - hp)) % b] += 1
                            if (h - hp) % b == 0:
                                assert buckets[0] == b
                            else:
                                step = next(i for i in range(1, b) if buckets[i])
                                assert step < b and b % step == 0
                                assert all(buckets[j] == (step if j % step == 0 else 0)
                                           for j in range(b))
                            phases += 1
                    classes += 1
    return classes, phases



def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mu(n):
    f = factor(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def lam(n, salt):
    out = 1
    for p, e in factor(n).items():
        trace = (p + salt) % 11 - 5
        before, cur = 1, trace
        for _ in range(1, e):
            before, cur = cur, trace * cur - before
        out *= cur
    return out


def check_hecke():
    locks = products = 0
    for b, v in product(range(1, 25), repeat=2):
        v0 = b * v // gcd(b, v)
        bs = v0 // v
        assert v0 % v == v0 % b == 0
        for k in range(1, 81):
            assert (k % v0 == 0) == (k % v == 0 and k % b == 0)
            locks += 1
        for m in range(1, 32):
            for salt in (0, 1, 7):
                total = 0
                for d in divs(gcd(bs, m)):
                    vp = v0 * d
                    assert vp % b == 0 and (v * b*b) % vp == 0
                    assert vp * (m // d) == v0 * m
                    total += mu(d) * lam(bs // d, salt) * lam(m // d, salt)
                assert total == lam(bs * m, salt)
                products += 1
    return locks, products


def check_corners():
    axes = [
        ("0.25995", "0.26005"),
        ("0.5624", "0.5625"),
        ("0.262265", "0.26306"),
        ("0.003200", "0.046750"),
    ]
    e0 = F(".013000")
    theta = F(7, 64)
    vals = []
    for y, q, p, w in product(*(tuple(map(F, a)) for a in axes)):
        n = y + w
        f = n - p
        h = 2*q + f - 1
        s = q - p
        e_diag = 2*f + h - y
        e_zero = 2*h - q
        e_same = 3*q + F(13, 4)*f - F(7, 4) - y/2
        e_diff = q + f + F(3, 2)*y - 1 + max(0, F(1, 4) + f/4 - y)
        vals.append((f, h, n + s, 2*h-s-3*e0, 3*h-2*n-3*e0,
                     e_diag, e_zero/2+e0/2, e_same/2+e0/2,
                     e_diff/2+theta*e0/2, 10*y-27*h+27*e0,
                     y-h-y/3, F(3, 5)*y-(y-h)))
    bounds = (
        min(r[0] for r in vals), max(r[1] for r in vals), max(r[2] for r in vals),
        max(r[3] for r in vals), max(r[4] for r in vals), max(r[5] for r in vals),
        max(r[6] for r in vals), max(r[7] for r in vals), max(r[8] for r in vals),
        max(r[9] for r in vals), min(r[10] for r in vals), min(r[11] for r in vals)
    )
    assert bounds[:5] == tuple(map(F, (".000090", ".169535", ".607035",
                                       "-.000165", "-.143995")))
    assert bounds[5:10] == tuple(map(F, ("-.001445", "-.105215",
                      "-.017393125", "-.0001921875", "-.42153")))
    assert all(x > 0 for x in bounds[10:])
    return len(vals), bounds


if __name__ == "__main__":
    print("paired prime classes and lift projections:", check_projection())
    print("lcm locks and Hecke model products:", check_hecke())
    count, bounds = check_corners()
    print("exact affine corners:", count, bounds)
    print("decimal presentation:", tuple(float(x) for x in bounds))
