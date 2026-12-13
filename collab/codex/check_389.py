"""Integer phase, old-scale, and rational cost checks for notes 387--389."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
from random import Random
import re

from check_296 import run_lean


def inv(n, c):
    return pow(n, -1, c)


def sqfree(n):
    return all(n % (i*i) for i in range(2, n+1) if i*i <= n)


def extension(stats):
    # Check the exact reindexing before removing the gcd.  Also check the
    # Fourier completion after extension, including nonunit multipliers.
    for c in range(1, 24):
        units = [a for a in range(c) if gcd(a, c) == 1]
        for u in range(1, 18):
            r = gcd(c, u)
            for g in range(1, 8):
                orig = Counter()
                reduced = Counter()
                extended = Counter()
                counts = Counter()
                for d in range(1, 36):
                    if gcd(d, c*g) == 1:
                        orig[g*u*inv(d, g*c) % (g*c)] += d
                    if gcd(d, c) == 1:
                        reduced[u*inv(d, c) % c] += d
                    counts[d % c] += d
                for a in units:
                    if counts[u*a % c]:
                        extended[inv(a, c)] += counts[u*a % c]
                assert all(not j % g and reduced[j//g] >= x for j, x in orig.items())
                if r == 1:
                    assert extended == reduced
                    stats['bijection'] += 1
                else:
                    stats['extension'] += 1
                assert sum(extended.values()) <= r*sum(range(r, 36, r))
            # Sum over all j in Z/c.  The nonmatching rows may run through
            # a proper subgroup, but have zero Fourier sum by orthogonality.
            for d in (1, 6, 11):
                direct, completed = Counter(), Counter()
                for a in units:
                    phase = 13*inv(a, c) % c
                    step = (u*a-d) % c
                    if not step:
                        direct[phase] += c
                    orbit = Counter((phase+j*step) % c for j in range(c))
                    t = gcd(step, c)
                    assert orbit == Counter({y: t for y in range(phase % t, c, t)})
                    if t == c:
                        completed.update(orbit)
                    stats['fourier_rows'] += 1
                assert direct == completed


def differences(stats):
    rng = Random(387)
    vals = [x for x in range(1, 80) if sqfree(x)]
    for _ in range(70000):
        s0, t0 = rng.choices(vals, k=2)
        m = gcd(s0, t0)
        s, t = s0//m, t0//m
        Q = m*s*t
        c = rng.randrange(1, 100)
        a = rng.randrange(1, 76)
        if gcd(c, a*Q) != 1:
            continue
        h1, h2 = rng.choices(range(-12, 13), k=2)
        k = h1*t-h2*s
        assert (h1*inv(a*s0, c)-h2*inv(a*t0, c)-k*inv(a*Q, c)) % c == 0
        v = rng.choice(vals)
        if gcd(v, Q) != 1:
            continue
        ell = rng.randrange(-21, 22)
        d = gcd(ell, s)
        p = s//d
        W = Q//p
        assert gcd(p, W) == 1 and W == m*d*t
        assert (inv((ell//d)*v*inv(t, s)*W, p)-inv(m*d*v*(ell//d), p)) % p == 0
        D = gcd(rng.randrange(1, Q+1), Q)
        if k % (v*D) == 0:
            assert h1 % gcd(D, s) == h2 % gcd(D, t) == 0
            assert D == gcd(D, s)*gcd(D, t)*gcd(D, m)
            stats['old_multiple'] += 1
        stats['phase'] += 1
        stats['shared_nonunit'] += int(m > 1 and d > 1 and p > 1)
        stats['zero_twist'] += int(p == 1)


def support(D, n):
    a = 1
    while (u := gcd(n, D)) > 1:
        a *= u
        n //= u
    return a, n


def scaled_polynomial(stats):
    # Finite multiplicative model of the unramified and conductor recurrences.
    for C in (1, 6, 12, 30):
        lam = {1: 1}
        for n in range(2, 98):
            p = next(i for i in range(2, n+1) if n % i == 0)
            y = n//p
            lam[n] = (2 if p % 3 else -1)*lam[y]
            if C % p and y % p == 0:
                lam[n] -= lam[y//p]
        for D in (1, 2, 4, 6, 9, 12, 30):
            alpha = {1: 1}
            for p in (2, 3, 5):
                if D % p:
                    continue
                for d, val in list(alpha.items()):
                    alpha[d*p] = -lam[p]*val
                    if C % p:
                        alpha[d*p*p] = val
            for n in lam:
                assert sum(z*lam[n//d] for d, z in alpha.items() if n % d == 0) == (
                    lam[n] if gcd(n, D) == 1 else 0)
                stats['euler'] += 1
            for u, j in product(range(1, 19), repeat=2):
                if u*j % D or u*j//D >= 98:
                    continue
                a, i = support(D, j)
                b, l = support(D, u)
                assert a*b % D == 0
                k = a*b//D
                common = gcd(i, l)
                val = 0
                for r in range(1, common+1):
                    if common % r or gcd(C, r) != 1 or not sqfree(r):
                        continue
                    mu = (-1)**sum(r % p == 0 for p in (2, 3, 5, 7, 11, 13, 17))
                    val += mu*lam[i//r]*lam[l//r]
                assert lam[k]*val == lam[u*j//D]
                stats['scaled'] += 1
                stats['overlap'] += int(k > 1 and common > 1)


def costs(stats):
    for b, s, q in product((3540, 3550), (2660, 2690), (5610, 5625)):
        b, s, q = (F(u, 10000) for u in (b, s, q))
        f, h = b+s-q, b+s+q-1
        assert f >= F(575, 10000) and 3*f <= s <= 2*h and 17*h >= 11*s
        assert 2*b+s <= F(979, 1000) and 2*b+2*s+q <= F(18105, 10000)
        assert b+q+4*s <= F(19935, 10000) and b+q+4*s+F(7, 96) > 2
        stats['box'] += 1
    # Work in logs with sigma = 1. Sweep the exact break points as well.
    for H in range(50, 101):
        h = F(H, 100)
        r = 1-h
        for m, d, v, L in product((0, r/4, r, 1), (0, r/4, r), (0, h/2, h), (0, F(-1, 2))):
            m, d, v, L = map(F, (m, d, v, L))
            if v >= h/2:
                for D in (0, h/2, h+m, 1+h):
                    l = 1+h-m-v-D
                    assert F(7, 16)*l+2*min(D-h, m)-D <= m
                    stats['large'] += 1
            if v > h/2 or m+d > r:
                continue
            P, R, V = 1-m-d, r-m-d, m+d+v
            T = L+P+V+R
            assert 1+d-2*(1+r+v-m)+T+R == L-d-v
            assert (T-1+m/2)/2-(d+v)/2 == L/2+r/2-m/4-d
            if m+d >= r/2:
                assert r/2-m/4-d <= 3*m/4
                stats['direct'] += 1
            if m+d <= r/2:
                assert V+R <= P
                if 7*R <= P:
                    assert V+3*R <= P
                    stats['small'] += 1
                else:
                    stats['lift'] += 1
            stats['dual'] += 1


def links():
    for n in (387, 388, 389):
        src, = Path(__file__).parent.glob(f'{n}-*.md')
        for target in re.findall(r'\]\(([^)]+)\)', src.read_text(encoding="utf8")):
            if not target.startswith("https:"):
                assert (src.parent/target).is_file(), (src.name, target)


if __name__ == "__main__":
    counts = Counter()
    extension(counts)
    differences(counts)
    scaled_polynomial(counts)
    costs(counts)
    print(dict(counts), flush=True)
    assert all(counts[n] for n in ("extension", "shared_nonunit", "zero_twist",
                                   "overlap", "small", "lift", "large", "direct"))
    links()
    run_lean(389, "QuotientTransfer")
