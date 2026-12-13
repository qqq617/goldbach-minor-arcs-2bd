"""Independent finite checks for 342-344. Standard library and pinned Lean."""
import cmath
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import gcd, log, pi, isqrt, fsum

from check_296 import run_lean
from check_340 import split_partial


@lru_cache(None)
def divisors(n):
    small = [j for j in range(1, isqrt(n)+1) if n % j == 0]
    return small + [n//j for j in reversed(small) if j*j != n]


def local_weight(l, v):
    """All powers above v, times the square-root of the remaining square part."""
    n = l
    while gcd(n, v) > 1:
        n //= gcd(n, v)
    return l//n * max(d for d in divisors(n) if n % (d*d) == 0)


def conductor_checks():
    cts = Counter()
    for a in range(1, 12):
        for c in range(a+1, 28):
            for cp in range(max(c, 2*a)+1):
                if c > max(cp, 2*a):
                    continue
                assert cp-c <= a
                assert c-cp <= min(c, 2*a)
                assert c-cp-a <= c//2
                for e in range(0, min(2*a, c+2*a-cp)+1):
                    for b in range(a+1):
                        assert 32*(b+cp-c-2*a)+7*e <= 16*b
                        cts["prime powers"] += 1
    for l in range(1, 721):
        for v in (1, 2, 6, 15, 24, 35, 121):
            W = local_weight(l, v)
            for c in divisors(l):
                for w in divisors(c):
                    if split_partial(c, w) != w:
                        continue
                    for c0 in divisors(c):
                        if gcd(w, c0) != 1 or gcd(c0, c//c0) != 1:
                            continue
                        lhs = gcd(v, w*c0)*gcd(c, w*w)
                        assert lhs <= w*W
                        cts["local weights"] += 1
                        cts["mixed factors"] += int(c0 > 1 and w > 1)
    return cts


def simultaneous():
    """Count collisions both directly and by first imposing the u*r' class."""
    cts = Counter()
    for p, v, C, D1, D2 in product((11, 13, 35, 55), (1, 2, 3, 7),
                                     (1, 9, 16, 36, 45), (1, 5, 11), (1, 2, 6)):
        if gcd(p, v) > 1:
            continue
        us = [u for u in range(5, 15) if gcd(u, C) == 1]
        rs = [r for r in range(1, 17) if gcd(v*r, p) == 1]
        tuples = Counter()
        second = defaultdict(Counter)
        for u, rp in product(us, rs):
            g = gcd(D2*u, v*rp)
            k = v*rp//g
            w = split_partial(C, k)
            q = k//w
            c0 = gcd(q, C)
            a = -D2*u//g * pow(p, -1, k)
            gamma = pow(a*pow(w, -1, q)*(C//c0), -1, q)
            assert gcd(gamma, q) == 1
            assert (v*rp) % (w*c0) == 0
            key = w, c0, gamma, q
            second[u][key] += 1
            cts["labels"] += 1
            for r in rs:
                alpha = D1*u*pow(v*r, -1, p) % p
                tuples[alpha, key] += 1
                cts["triples"] += 1
        direct = sum(n*n for n in tuples.values())
        pairs = {}
        for u, up in product(us, repeat=2):
            assert max(second[u].values()) <= len(divisors(u*D2))
            pairs[u, up] = sum(n*second[up][a] for a, n in second[u].items())
        p1 = p//gcd(D1, p)
        count = sum(pairs[u, up] for u, up in product(us, repeat=2)
                    for r, r1 in product(rs, repeat=2) if (u*r1-up*r) % p1 == 0)
        assert count == direct
        cts["collisions"] += count
        cts["blocks"] += 1
    return cts


def loggamma(z):
    # Shift the right half-plane to the asymptotic region.
    assert z.real > 0
    acc = 0j
    while z.real < 20:
        acc -= cmath.log(z)
        z += 1
    acc += (z-0.5)*cmath.log(z)-z+0.5*log(2*pi)
    for j, c in enumerate((1/12, -1/360, 1/1260, -1/1680, 1/1188, -691/360360)):
        acc += c/z**(2*j+1)
    return acc


def log_kernel(z, t, delta, weight):
    if weight:
        return -z*log(2*pi)+loggamma(z+(weight-1)/2)
    return -z*log(pi)+loggamma((z+delta+1j*t)/2)+loggamma((z+delta-1j*t)/2)


def contour_checks():
    # Gaussian in log y. Its Mellin transform is exp(s^2/2) up to a constant.
    # Test the same inverse Mellin integral on both admissible lines.
    specs = [(t, d, 0) for t in (0, 7j/64, 1.2, 5, 22) for d in (0, 1)]
    specs += [(0, 0, w) for w in (2, 12, 40)]
    worst = 0.0
    cases = 0
    for spec in specs:
        values = []
        for line in (0.25, 0.5):
            step = 1/48
            mesh = [line+1j*step*j for j in range(-576, 577)]
            coeff = [cmath.exp((1-z)**2/2+log_kernel(z, *spec)
                               -log_kernel(1-z, *spec)) for z in mesh]
            row = []
            for ratio in (0.002, 0.05, 0.7, 5, 25, 100):
                a = [c*cmath.exp(-log(ratio)*z) for c, z in zip(coeff, mesh)]
                row.append(complex(fsum(t.real for t in a), fsum(t.imag for t in a))*step)
            values.append(row)
        for a, b in zip(*values):
            diff = abs(a-b)/(1+abs(a)+abs(b))
            assert diff < 1e-11
            worst = max(worst, diff)
            cases += 1
    return cases, worst


def grid():
    counts = Counter()
    s = 1400
    for r in range(s//4, s//2, 5):
        for x in range(r, min(s//2, r+s//4+1), 7):
            w = max(s+2*(x-r), 3*s//7+2*x)
            for y in {s, (s+w)//2, s+x, s+x//2}:
                l = 2*y-s-w
                assert l <= min(2*r, 4*s//7)
                assert l+2*x-s//7 <= w and s+3*x+s//7 <= 2*w
                for u in (0, s//7, 2*s//7, 3*s//7):
                    if u <= s//7:
                        assert max(2*x+y-s-r, 4*x-s, y+4*x+u-s-w,
                                   s+6*x+2*u-2*w) <= w
                    if s//7 <= u <= 2*s//7:
                        assert l+2*x+max(-u, s-y)+max(0, w-y-u) <= w
                    if u >= 2*s//7:
                        assert l+max(r, w-2*u) <= w
                    counts["switched"] += 1
    # Independent counterexample to the earlier low-frequency bound.
    r, x = 500, 650
    w, y = max(s+2*(x-r), 3*s//7+2*x), s+x
    assert 3*x+s//7 > w and 2*x+y-s-r <= w
    # The two endpoints in (7) of 344 and the two affine cuts. Unit = 1/(14*10^6).
    scale = 14*10**6
    worst = [-100*scale, -100*scale]
    for X in (138350, 138700, 139000, 139370, 139380, 139900, 140000):
        for P in range(482500, 500001, 500):
            for E in range(45000, 62501, 500):
                x, p, e = 14*X, 14*P, 14*E
                q = p+e
                if q < 545000*14:
                    continue
                cut = max(13*x//2+2*p+3*e//2-2*scale, 97*x//14+e//2-scale)
                if cut > -280*14:
                    assert X > 139380
                    continue
                counts["short"] += 1
                counts["new"] += int(7*x+e//2 > scale-300*14)
                f, h = x-e, x+p+q-scale
                r, y = 2*x-h, 7*x+e-scale
                delta = 2*scale-2*q-6*x
                z0 = f//2-max(0, r-4*x//7)
                assert cut == f-z0-delta
                assert 6100*14 <= z0 <= x//2 and r+z0 <= x-12000*14
                for z in {0, z0, z0+1, h-x//2, y, y+1, h}:
                    loss = 7*max(0, z-y)
                    terms = (loss+32*(f-max(z, z0)-delta),
                             loss+32*(f+min(r-x, h-2*z)-delta))
                    assert terms[0] <= -7000*14 and terms[1] <= -10000*14
                    worst = [max(x0, x1) for x0, x1 in zip(worst, terms)]
                    counts["knots"] += 1
    return counts, worst


if __name__ == "__main__":
    print("342 collisions", simultaneous(), flush=True)
    print("343 conductors", conductor_checks(), flush=True)
    print("343 contour tests (count and max normalized error)", contour_checks(), flush=True)
    print("343 and 344 grids (maxima in units of 1/448000000)", grid(), flush=True)
    run_lean(344, "MixedInverse", "MixedShort")
