"""Finite and numerical checks of notes 338 to 340, using only the standard library."""
import cmath
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import gcd, pi, sqrt
from random import Random

from check_296 import run_lean


def split_partial(c, k):
    """Prime powers of k strictly between 1 and the corresponding power in c."""
    w = 1
    d, n = 2, k
    while d <= n:
        if n % d == 0:
            j = 1
            while n % d == 0:
                j *= d
                n //= d
            if c % (j*d) == 0:
                w *= j
        d += 1
    return w


def phases():
    counts = Counter()
    for p, v, A, C in product((7, 11, 21, 35), (1, 2, 3, 5, 7),
                              (-12, -1, 2, 5, 11, 27), (1, 16, 27, 36, 75, 144, 270)):
        seen = defaultdict(set)
        for r in range(1, 81):
            m = v*r
            if gcd(m, p) != 1:
                continue
            g = gcd(A, m)
            k = m//g
            inv = pow(m, -1, p)
            x = (-A//g*pow(p, -1, k)) % k
            assert gcd(k, x) == 1
            # Original phase, real phase from reciprocity and new rational phase.
            assert (A*inv*m - A - p*g*x) % (p*m) == 0
            w = split_partial(C, k)
            q = k//w
            a = gcd(C, q)
            W = C//a
            assert C % w == 0 and gcd(q, w) == gcd(W, q) == gcd(W, a) == 1
            assert r % (w//gcd(v, w)) == 0
            x1 = x*pow(w, -1, q) % q
            x2 = x*pow(q, -1, w) % w
            assert (x1*w + x2*q - x) % k == 0
            t = pow(x1*W, -1, q)
            b = (x1*t*W-1)//q
            assert x1*t*W*W-q*b*W == W
            key = g, w, a
            assert all((t*M-T*q) % (q*M) for T, M in seen[key])
            seen[key].add((t, q))
            counts["fractions"] += 1
            counts["partial"] += w > 1
            counts["partial and exact"] += w > 1 and a > 1
            counts["cancelled"] += g > 1
    return counts


def eta_form(z, level):
    # Delta at level 1 and the weight two newform eta(z)^2 eta(11z)^2.
    q = cmath.exp(2j*pi*z)
    term, prod = q, 1
    assert abs(q) < 1
    while abs(term) > 1e-18:
        prod *= (1-term)**24 if level == 1 else ((1-term)*(1-term**11))**2
        term *= q
    return q*prod


def analytic_spot_checks():
    # Complex number spot checks only. Finite algebra and scales use integers.
    largest = 0.0
    counts = Counter()
    for c, p, v, r, D, h in product((1, 11), (37, 41), (1, 3), (1, 2, 4, 7, 11, 22, 33),
                                     (-13, 1, 4, 6, 11), (0.5, 1, 2)):
        g = gcd(D, v*r)
        k = v*r//g
        x = -D//g*pow(p, -1, k) % k
        W = c//gcd(c, k)
        d = pow(x*W, -1, k)
        weight = 12 if c == 1 else 2
        height = h/(sqrt(W)*k)
        z = D*pow(v*r, -1, p) % p / p + 1j*height
        u = D/(p*v*r) + 1j*height
        # Avoid an underresolved product near the real axis in either evaluation.
        dual = -d/k - 1/(k*k*W*u)
        if min(height, dual.imag) < .004:
            continue
        predicted = (-1 if W == 11 else 1)*(-1/(k*sqrt(W)*u))**weight*eta_form(dual, c)
        actual = eta_form(z, c)
        err = abs(predicted-actual)*height**(weight/2)
        largest = max(largest, err)
        assert err < 2e-10, (c, p, v, r, D, h, err)
        counts[(c, W)] += 1
    assert len(counts) == 3
    return dict(counts), largest


def poles():
    # For small real primitive characters, 338 section 2 before using an L-series.
    counts = Counter()
    for d in (1, 3, 5, 7, 11):
        chi = ([1] if d == 1 else
               [0 if a == 0 else (1 if pow(a, (d-1)//2, d) == 1 else -1)
                for a in range(d)])
        for k in range(1, 57):
            per = d*k//gcd(d, k)
            for x in (1, 2, 3):
                if gcd(x, k) != 1:
                    continue
                for j in range(1, 16):
                    residue = sum(chi[i % d]*cmath.exp(2j*pi*((i*j*x) % k)/k)
                                  for i in range(per))/per
                    present = (k % d == 0 and j % (k//d) == 0 and gcd(j//(k//d), d) == 1)
                    assert abs(abs(residue) - (1/sqrt(d) if present else 0)) < 1e-12
                    counts["means"] += 1
                    counts["present"] += present
    assert counts["present"] > 0
    return counts



def hecke():
    """Compare a square at every prime, including missing local factors."""
    rng = Random(339)
    counts = Counter()
    for level in (1, 2, 9, 11, 36, 125, 144, 270, 7*13*17):
        @lru_cache(None)
        def coeff(n):
            if n == 1:
                return 1
            p = 2
            while n % p:
                p += 1
            if n == p:
                return 0 if level % (p*p) == 0 else (p % 5)-2
            return (coeff(p)*coeff(n//p) -
                    (coeff(n//(p*p)) if level % p and n % (p*p) == 0 else 0))

        for length in (2, 7, 12, 35, 63):
            a = [rng.randrange(-10, 11) for _ in range(length+1)]
            lhs = sum(a[m]*coeff(m) for m in range(1, length+1))**2
            c = Counter()
            for h in range(1, length+1):
                if gcd(h, level) != 1:
                    continue
                for i, j in product(range(1, length//h+1), repeat=2):
                    c[i*j] += a[h*i]*a[h*j]
                    counts["triples"] += 1
            assert lhs == sum(c[n]*coeff(n) for n in c)
            counts["squares"] += 1
        coeff.cache_clear()
    return counts


def exponents():
    """Use millionths, twice z for breakpoints and 64 times the squared loss."""
    unit = 10**6
    counts = Counter()
    worst = [-unit*64, -unit*64]
    for e in [47000, 48000, 50000, 54000, 58000, 60000, 62500]:
        for p in [547000-e, 500000, (1047000-e)//2]:
            q = p+e
            top = (1999400-e)//14
            for x in [133920, 134000, 137630, 138350, top]:
                assert 547000 <= q <= 562500 and 14*x+e <= 1999400
                h = x+p+q-unit
                r, f = 2*x-h, x-e
                Y = 8*x-unit-f
                delta = 2*unit-2*q-6*x
                cut = 4*p+e-2*unit
                assert 2*r+cut == 2*x-e and 0 < cut <= x
                assert 2*f-cut == f+2*r-x and 2*r-x == f-cut
                assert 2*r >= x and f <= r <= x-31500
                assert 2*(delta-f)+cut == 2*unit-14*x-e
                for zz in {0, cut, 2*max(0, Y), 2*h-x, 2*h, h}:
                    assert 0 <= zz <= 2*h
                    loss = 32*max(0, -Y) + 7*max(0, zz-2*max(0, Y))
                    first = loss+64*(f-delta)-32*max(zz, cut)
                    second = loss+64*(f+min(r-x, h-zz)-delta)
                    worst = [max(worst[0], first), max(worst[1], second)]
                    assert first <= -230*64 and second <= -3300*64
                    counts["knots"] += 1
                counts["boxes"] += 1
    return counts, worst


if __name__ == "__main__":
    print("338 phases", phases(), flush=True)
    print("338 pole means", poles(), flush=True)
    print("338 numerical eta checks (counts and maximum error)",
          analytic_spot_checks(), flush=True)
    print("339 Hecke squares", hecke(), flush=True)
    print("340 grid (maxima in units of 1/64000000)", exponents(), flush=True)
    run_lean(340, "RaisedFourth", "ShortFourth")
