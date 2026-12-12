"""Independent exact checks for the integer expansion and the reciprocal phases."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd
from random import Random

from check_moments import factors, divs, mu


@lru_cache(None)
def chains(n, j):
    """Ordered decompositions using j factors strictly larger than one."""
    if j == 0:
        return int(n == 1)
    if n < 2 ** j:
        return 0
    return sum(chains(n // d, j-1) for d in divs(n) if d > 1)


def rough_logarithm(ct):
    for n in range(1, 10001):
        fac = factors(n)
        k = sum(e for p, e in fac)
        co = sum((Q((-1)**(j-1) * chains(n, j), j) for j in range(1, k+1)), Q(0))
        expect = Q(1, k) if len(fac) == 1 else Q(0)
        assert co == expect
        for cut in (1, 2, 5, 11, 23):
            rough = all(p > cut for p, e in fac)
            if rough and n < (cut+1)**7:
                assert k <= 6
                assert co == sum(Q((-1)**(j-1) * chains(n, j), j) for j in range(1, 7))
                ct["six-term cutoff"] += 1
                if len(fac) == 1 and k > 1:
                    ct["proper powers at cutoff"] += 1
            small = sum(p <= cut for p, e in fac)
            values = [d for d in divs(n) if all(p <= cut for p, e in factors(d))]
            short = sum(mu(d) for d in values if len(factors(d)) < 4)
            assert small >= 4 or short == rough
            assert sum(mu(d) for d in values) == rough
            ct["rough inclusion-exclusions"] += 1
        ct["ordered logarithms"] += 1


def phase_reciprocity(ct):
    rng = Random(394857)
    for _ in range(30000):
        u1, u2 = rng.choices([7, 11, 13, 17, 19], k=2)
        j1, j2 = rng.choices([1, 2, 3, 5, 6], k=2)
        w, d = rng.choices(range(1, 39), k=2)
        r, s = j1*j2, u1*u2
        valid = gcd(j1*w, u1*d) == 1 and gcd(j2*w, u2*d) == 1
        assert valid == (gcd(r*w, s*d) == 1)
        ct["unit conditions"] += 1
        if not valid:
            continue
        h1, h2 = rng.choices([h for h in range(-12, 13) if h], k=2)
        k = h1*u2*j2 - h2*u1*j1
        theta = Q(h1*pow(j1*w, -1, u1*d), u1*d) - Q(h2*pow(j2*w, -1, u2*d), u2*d)
        direct = Q(k*pow(r*w, -1, s*d), s*d)
        reverse = Q(k, r*s*w*d) - Q(k*pow(s*d, -1, r*w), r*w)
        assert (theta-direct).denominator == 1
        assert (theta-reverse).denominator == 1
        ct["both phase directions"] += 1
        if u1 == u2 or gcd(j1, j2) > 1:
            ct["phases with a repeated factor"] += 1


def frequency_lines(ct):
    for a, b in product(range(1, 28), repeat=2):
        g = gcd(a, b)
        for H in (1, 2, 5, 12):
            dist = Counter(h1*a-h2*b for h1 in range(-H, H+1)
                           for h2 in range(-H, H+1) if h1 and h2)
            assert dist[0] * max(a, b) <= 2*H*g
            for k, m in dist.items():
                assert k % g == 0
                assert (m-1)*max(a, b) <= 2*H*g
                assert (m*m - 2*m)*max(a,b)**2 <= (2*H*g)**2
            ct["integer frequency lines"] += 1


def exponents(ct):
    for n, y, b, f, inner in product(
            (Q(127,1000), Q(16,100), Q(1,5), Q(231,1000), Q(37,160), Q(1,4)),
            (Q(67,192), Q(3,8), Q(2,5), Q(7,16), Q(1,2), Q(9,16)),
            (Q(111,256), Q(7,16), Q(12,25), Q(1,2)),
            (Q(0), Q(1,32), Q(1,16)), (0,1)):
        j = f*inner
        w, d = b+f-j, 1-n-y
        t, h = n+j, b+f-y
        m0, m1 = 2*n+d-w, 2*j+w-d
        assert min(m0,m1) == t-abs(n+d-j-w)
        assert 2*w+2*j+m0 == 2*d+2*n+m1 == 2*t+d+w
        assert 2*t+2*h-d-w == 3*t+b+f-y-1
        assert 1 + (t+h) + m0 == 4*n+2*j+2*d
        assert 1 + (t+h) + m1 == 4*j+2*n+2*w
        norm = Q(7,64)+max(0,Q(1,4)-t)+2*t+2*h-d-w
        if not inner:
            assert norm <= 2*n-Q(5,64)-y and h-t <= Q(9,16)-n-y
            if n <= Q(231,1000):
                assert (1-n)/2 >= Q(9,16)-n+Q(1,1000)
                assert (1-n)/2 >= 2*n-Q(5,64)+Q(1,1600)
        elif n <= Q(16,100):
            assert norm <= 2*n+Q(3,64)-y and h-t <= Q(1,2)-n-y
        if y >= Q(67,192):
            assert 2*h-(d if m0<=m1 else w) <= -Q(1,16)
        ct["two-direction rational checks"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    counts = Counter()
    for fn in (rough_logarithm, phase_reciprocity, frequency_lines, exponents):
        fn(counts)
    for name, count in counts.items():
        assert count > 0
        print(name, count)
