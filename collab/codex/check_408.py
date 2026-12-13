"""Finite checks for 408, independent of the c084 floating point search."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

from check_296 import run_lean


def factors(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def phi(n):
    for p in factors(n):
        n = n//p*(p-1)
    return n


def gamma(d, A, n, a):
    ps = list(factors(d))
    if prod(ps) != d:
        return F(0)
    return prod((F(-1) if A*n % p == 0 else
                 F(0) if a % p == 0 else F(1, p-1)) for p in ps)


def centers(stats):
    for A, n, a in product((30, 98, 418, 5158), (7, 11, 35, 77, 5005),
                           (1, 3, 9, 15, 25, 27, 35)):
        if n >= A or gcd(A, a*n) != 1:
            continue
        for j in range(1, 96):
            h = sum(gamma(d, A, n, a) for d in range(1, j+1) if j % d == 0)
            h_direct = prod(F(p, p-1) for p in factors(j) if a % p) if gcd(A*n, j) == 1 else 0
            assert h == h_direct
            old = F(1, phi(a*j)) if gcd(j, A) == gcd(n, a*j) == 1 else F(0)
            assert old == F(int(gcd(n, a) == 1), phi(a)*j)*h
            stats["convolution and unit center"] += 1


def switch(stats):
    for l, e, k0, m0 in product((1, 3, 5, 15), (1, 3, 7, 21),
                                (1, 3, 5, 11, 17), (1, 3, 9, 15, 25, 35)):
        n = 13*19*23*29
        a = l*e
        A = n+a*k0*m0
        assert gcd(A, n*a) == 1
        T = (A-n)//a

        def weight(b):
            return F(b+5, 3*b+1) if 3 <= b <= 100 else 0

        first = {k: weight(l*k) for k in range(1, T+1)
                 if (A-n) % (a*k) == 0 and gcd(A, k) == 1}
        other = {}
        for m in range(1, T+1):
            if (A-n) % (a*m):
                continue
            assert gcd(A, m) == 1 and gcd(A, T//m) == 1
            other[T//m] = weight((A-n)//(e*m))
            if gcd(m, e) > 1 and other[T//m]:
                stats["shared m,e with nonzero weight"] += 1
        assert first == other
        stats["cofactor bijections"] += 1


def periods(stats):
    for j, s, t in product(range(1, 12), range(1, 11), range(1, 11)):
        if gcd(s, t) != 1:
            continue
        assert phi(j*s)*phi(j*t) == phi(j)*phi(j*s*t)
        stats["periods"] += 1
        if gcd(j, s*t) > 1:
            stats["noncoprime common modulus"] += 1
        for u, v in product((13, 17, 19, 23, 29, 31), repeat=2):
            if u == v or (u-v) % j:
                continue
            A = 2*37
            b = (u-v)//j
            r = F(A, u*j*s*t)+F(A*b*pow(v*s, -1, u*t), u*t)
            z = (r % 1)*(j*s*t)
            assert z.denominator == 1 and (u*z-A) % (j*s) == (v*z-A) % (j*t) == 0
            stats["CRT phases"] += 1


def scales(stats):
    # One unit is 10^-5. The grid deliberately includes exact critical faces.
    for x, p, e, t in product((13938, 21875, 23000, 25000), (46650, 48700, 50000),
                              (2900, 5700, 6250), (0, 2250, 6250, 7000)):
        if p+e < 52900:
            continue
        assert x-t-e >= 688 and p-t >= 39650 and 2*(p-t) <= 100000
        assert x+2*p+e-t-100000 >= 6488
        assert x+p+e-100000 <= -18750
        assert 64*(2*x+t+e-75000)+700000 <= -64*812
        stats["forward scales"] += 1
    for x, y, p, e in product((21875, 22400, 22800, 23000, 23500, 25000),
                              (21875, 23000, 23100, 24000, 24400, 25000),
                              (48500, 49800, 50000), (4100, 5200, 5700, 6250)):
        b, q = x+y, p+e
        top = 2*x+e+2*p-150000
        if x > y or 3*y+x > 100000 or q < 52900 or top < 0:
            continue
        assert (b+top < p) == (3*x+y+q < 150000)
        u = b+q-100000
        for t in sorted({0, top//2, top, top+100, p-47500}):
            r = 100000-p+t
            for i in (0, 1):
                lo, hi = 2*b+e+i*t-100000, u-(1-i)*t
                assert hi-lo == p-b-t
                real = max(0, lo) < min(e, hi)
                assert real == (b+t < p and hi > 0)
                if i and top > 0 and t <= top:
                    assert real == (b+t < p)
                # Try exact rational midpoints and each boundary as well as no split.
                for j2 in {0, 2*lo, 2*hi, max(0, lo)+min(e, hi)}:
                    if j2 < 0 or j2 >= 2*e:
                        continue
                    s2 = 2*(e+i*t)-j2
                    f2, h2 = 2*(b-r)+s2, 2*(b+r-100000)+s2
                    success = f2 > 0 and b+r < 100000 and 4*b+s2 < 200000
                    assert success == (2*lo < j2 < 2*hi and b+t < p)
                    stats["window comparisons"] += 1
                    if not success:
                        continue
                    assert 0 < f2 <= h2 and f2+h2 < s2 <= 17500
                    assert 2*f2+4*h2+s2-2*b < -2*f2
                    stats["Weil exponents"] += 1
    assert 2*46000+6250+2250-100000 == 500
    assert 46000+56250-100000 == 2250


def finite():
    stats = Counter()
    centers(stats)
    switch(stats)
    periods(stats)
    scales(stats)
    assert len(stats) == 9 and min(stats.values()) > 0
    print(dict(stats), flush=True)


if __name__ == "__main__":
    finite()
    run_lean(408, "SmallCofactor")
