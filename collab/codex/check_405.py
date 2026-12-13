"""Finite identities and scale endpoints for 405, not asymptotic tests."""
from collections import Counter
from itertools import product
from math import gcd, prod
from random import Random

from check_296 import run_lean


def residues(stats):
    for s in (3, 5, 7, 11, 13, 17, 19):
        for c in range(2, 48):
            for b in range(1, c):
                if gcd(b, c) != 1:
                    continue
                zz = [z for z in range(-s, s+1) if (b+c*z) % s == 0]
                if c % s == 0:
                    assert not zz
                    stats["omitted primes"] += 1
                    continue
                assert len(zz) == 2+(b % s == 0) and zz[1]-zz[0] == s
                assert all((b+c*z)//s % c == b*pow(s, -1, c) % c for z in zz)
                stats["line representatives"] += 1
    # The endpoints -s and s can both occur for b divisible by s.


def primitive(stats):
    # Exact density conditional on primitivity modulo the product.
    for j in (1, 2, 3, 4):
        primes = (2, 3, 5, 7)[:j]
        Q = prod(primes)
        hist = Counter()
        for u, v in product(range(Q), repeat=2):
            if gcd(Q, gcd(u, v)) != 1:
                continue
            row = tuple(-v*pow(u, -1, s) % s if u % s else s for s in primes)
            hist[row] += 1
            stats["primitive residues"] += 1
        assert len(hist) == prod(s+1 for s in primes)
        assert set(hist.values()) == {prod(s-1 for s in primes)}
        stats["joint classes"] += len(hist)


def lines(stats):
    rng = Random(405)
    for _ in range(8000):
        primes = rng.sample([7, 11, 13, 17, 19, 23, 29], rng.choice((3, 4)))
        zz = [rng.randrange(-2, 3) for _ in primes]
        Q = prod(primes)
        root = sum(-z*(Q//s)*pow(Q//s, -1, s)
                   for z, s in zip(zz, primes)) % Q
        # Reduce a basis of the lattice by the planar Euclidean algorithm.
        e, f = (Q, 0), (root, 1)
        def norm(x):
            return x[0]**2+x[1]**2
        while True:
            if norm(e) > norm(f):
                e, f = f, e
            dot = sum(x*y for x, y in zip(e, f))
            if 2*abs(dot) <= norm(e):
                break
            r = (2*dot+norm(e))//(2*norm(e))
            f = f[0]-r*e[0], f[1]-r*e[1]
        v, u = e
        b, c = f
        assert abs(v*c-b*u) == Q and norm(e) <= 2*Q
        for z, s in zip(zz, primes):
            assert (v+u*z) % s == (b+c*z) % s == 0
            if v+u*z == 0:
                assert all(u % t == 0 for w, t in zip(zz, primes) if w != z)
                stats["zero expressions"] += 1
        if len(set(zz)) == len(zz):
            assert all(v+u*z != 0 for z in zz)
            stats["distinct intercepts"] += 1
        stats["bases"] += 1


def powers(stats):
    # Four slots can have one to four distinct primes. In each event
    # expansion check the exponent identity in (9), including multiplicity.
    a = 39500
    for x, h, k in product((229990, 230010), (164940, 165030), (601700, 603000)):
        for d in range(1, 5):
            for j in range(1, d+1):
                step = (4-d+j)*h+(d-j)*(x-a)+j*(x-h)+j*x-(j-1)*a-j*x
                assert step == 4*x-3*a+(4-d)*(h+a-x)
                loss2 = 2*(j*x-k) if j <= 2 else max(2*(h-x), j*x+(j-1)*a-2*k)
                assert 2*step+loss2 < 2*(2*x+2*h-a-12800)
                stats["fourth power costs"] += 1
    for x, y, z, p, e in product((229990, 230010), (229990, 230010),
                                 (229990, 230010), (499990, 500000), (62490, 62500)):
        if not x <= y <= z:
            continue
        w = 1000000-x-y-z
        f = x+w-p
        h = 2*(p+e)+f-1000000
        assert 2*x+2*h-a-4*(x-f) < -9200
        assert 601700 < x+w+e-f+a < x+w+e < 603000
        stats["balanced endpoints"] += 1


def finite():
    stats = Counter()
    residues(stats)
    primitive(stats)
    lines(stats)
    powers(stats)
    assert min(stats.values()) > 0
    print(dict(stats), flush=True)


if __name__ == "__main__":
    finite()
    run_lean(405, "QuotientTransfer", "RightProduct", "SplitCriteria",
             "BalancedCore", "BalancedProjection", "PrimitiveFourth")
