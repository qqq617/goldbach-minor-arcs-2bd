"""Exact small-modulus and scale tests for 404. No numerical spectral tests."""
from collections import Counter
from itertools import product
from math import gcd
from random import Random

from check_296 import run_lean


def lift(stats):
    # Inverse lifts even when a**2 divides c. Use integer vectors of residues.
    for a, cp in product((2, 3, 5, 7, 11), range(2, 40)):
        c = a*cp
        for d in range(1, cp):
            if gcd(d, cp) != 1:
                continue
            lam = (3*d+1) % a
            lifted = [(d-cp*(lam+ell)) % c for ell in range(a)]
            assert len(set(lifted)) == a
            actual = {pow(z, -1, c) for z in lifted if gcd(z, c) == 1}
            q0 = pow(d, -1, cp)
            all_lifts = {q0+cp*j for j in range(a)}
            assert actual == {r for r in all_lifts if gcd(r, c) == 1}
            stats["inverse lifts"] += 1
            stats["square in c"] += cp % a == 0
            stats["nonunit added"] += len(all_lifts)-len(actual)
            for n in (-34, -21, -a, 0, a, 15, 101):
                row = Counter(n*r % c for r in all_lifts)
                if n % a == 0:
                    assert row == {(a*((n//a)*q0 % cp)): a}
                else:
                    # The a phases fill a complete coset of the a-th roots.
                    assert len(row) == a and len({v % cp for v in row}) == 1
                stats["orthogonality"] += 1


def fourier(stats):
    # The finite Poisson kernel at frequency j has phase
    # j*(c*lambda + a*z) mod a*c. Keeping j=0 mod a is translation averaging.
    for a, c, j in product((2, 3, 5, 7), range(2, 40), range(-9, 10)):
        for z in range(c):
            if gcd(z, c) != 1:
                continue
            lam, B = (2*c+1) % a, c*5+3
            x = pow(z, -1, c)
            base = j*(c*lam+a*z)+a*B*x
            assert base % (a*c) == (c*j*lam+a*((B*x+j*z) % c)) % (a*c)
            phases = {(base+c*j*l) % (a*c) for l in range(a)}
            if j % a == 0:
                assert phases == {base % (a*c)}
            else:
                assert len(phases) == a and len({p % c for p in phases}) == 1
            stats["translated column"] += 1
            if c % a:
                q = c*lam+a*z
                assert gcd(q, c) == 1
                assert (x-a*pow(q, -1, c)) % c == 0
                stats["unit return"] += 1


def differences(stats):
    rng = Random(404)
    for _ in range(22000):
        a = rng.choice((3, 5, 7, 11))
        cp = rng.choice((5, 7, 11, 12, 13, 15, 21, 25, 35))
        s = rng.randrange(1, 200)
        t = s+a*rng.randrange(0, 8)
        if gcd(s*t, a*cp) > 1:
            continue
        h, H = rng.randrange(-100, 101), rng.randrange(-100, 101)
        k = h*t-H*s
        assert (k % a == 0) == ((h-H) % a == 0)
        stats["class comparison"] += 1
        if k % a == 0:
            b = h*pow(s, -1, a) % a
            x, y = (h-b*s)//a, (H-b*t)//a
            assert x*t-y*s == k//a
            assert (x*pow(s, -1, cp)-y*pow(t, -1, cp) -
                    k//a*pow(s*t, -1, cp)) % cp == 0
            stats["positive grouping"] += 1
        if s == t:
            assert ((h-H)*pow(s, -1, cp)-k*pow(s*t, -1, cp)) % cp == 0
            stats["repeat cancellation"] += 1


def scales(stats):
    a = 39500
    for x, y, z, p, e in product((229990, 230010), (229990, 230010),
                                 (229990, 230010), (499990, 500000), (62490, 62500)):
        if not x <= y <= z:
            continue
        w, q = 1000000-x-y-z, p+e
        f = x+w-p
        h = 2*q+f-1000000
        assert 39980 <= f <= 40030 and 164940 <= h <= 165030
        assert 2*f+h-a-x < -24000
        b = 2*f+e+3*h//2-w-x-a//2
        first = 64*b+7*(f-a)+32*(500000-x-2*e+f+h-e)
        second = (64*(f+h+x//2-w-e-3*a//2)+7*(f-a)
                  +32*(500000-2*x+f+h-2*a))
        assert first < -64*25000 and second < -64*28000
        stats["scale endpoints"] += 1


def finite():
    stats = Counter()
    lift(stats)
    fourier(stats)
    differences(stats)
    scales(stats)
    assert min(stats.values()) > 0
    print(dict(stats), flush=True)


if __name__ == "__main__":
    finite()
    run_lean(404, "QuotientTransfer", "RightProduct", "SplitCriteria",
             "BalancedCore", "BalancedProjection")
