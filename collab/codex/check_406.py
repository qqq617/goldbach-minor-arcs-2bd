"""Integer and Gaussian-integer checks for the fourth power in 406."""
from collections import Counter
from itertools import permutations, product
from math import gcd, prod
from random import Random

from check_296 import run_lean


def norm(x):
    return int((x*x.conjugate()).real)


def labels(stats):
    rng = Random(406)
    for _ in range(3000):
        row = [complex(rng.randrange(-3, 4), rng.randrange(-3, 4))
               for _ in range(rng.randrange(9))]
        z = sum(row, 0j)
        v = sum(norm(x) for x in row)
        b2 = sum(x*x for x in row)
        b3 = sum(norm(x)*x for x in row)
        b4 = sum(norm(x)**2 for x in row)
        u = sum((a*b.conjugate()*c*d.conjugate()
                 for a, b, c, d in permutations(row, 4)), 0j)
        assert u == (norm(z)**2-4*v*norm(z)-2*(b2*z.conjugate()**2).real
                     +2*v**2+norm(b2)+8*(b3*z.conjugate()).real-6*b4)
        assert norm(z)**2 <= 2*u.real+120*v*v
        assert abs(u.real) <= 2*norm(z)**2+63*v*v
        stats["distinct power"] += 1
        if 1 <= len(row) <= 6:
            norms = [norm(sum(e*x for e, x in zip(signs, row)))
                     for signs in product((-1, 1), repeat=len(row))]
            assert sum(norms) == len(norms)*v
            assert sum(n*n for n in norms) >= len(norms)*v**2
            stats["random sign"] += 1
        # Correlation of the two nonzero frequencies after deleting both axes.
        w = dict(enumerate(row, -len(row)//2))
        for k in range(-7, 8):
            if not k:
                continue
            a = sum(w.get(t+k, 0j)*x.conjugate()
                    for t, x in w.items() if t and t+k)
            b = sum(w.get(t+k, 0j)*x.conjugate() for t, x in w.items())
            assert a == (b-w.get(k, 0j)*w.get(0, 0j).conjugate()
                         -w.get(0, 0j)*w.get(-k, 0j).conjugate())
            stats["axis subtraction"] += 1


def reductions(stats):
    rng = Random(16406)
    for _ in range(11500):
        primes = rng.sample([17, 29, 41, 53, 89, 101, 113], 4)
        Q = prod(primes)
        ell = [rng.choice((-3, -2, -1, 1, 2, 3)) for s in primes]
        k = sum((-1)**i*l*(Q//s) for i, (l, s) in enumerate(zip(ell, primes)))
        assert gcd(k, Q) == 1
        stats["unit difference"] += 1
        A, a, g = 2*rng.randrange(1, 150), rng.choice((3, 5, 7)), rng.randrange(1, 13)
        c = rng.randrange(13, 126)
        if gcd(c, A*a*Q) != 1:
            continue
        b = gcd(g, c)
        cp = c//b
        assert cp > 1 and gcd(cp, A*a*g//b) == 1
        j = rng.randrange(-9, 10)
        inv = Counter()
        for d in range(1, c):
            if gcd(d, c) != 1:
                continue
            t = A*a*g*pow(d, -1, c)
            y = (t//b) % cp
            inv[y] += 1
            assert gcd(y, cp) == 1
            left = j*d+sum((-1)**i*t*l*pow(s, -1, c)
                           for i, (l, s) in enumerate(zip(ell, primes)))
            right = j*d+A*a*g*k*pow(Q*d, -1, c)
            assert (left-right) % c == (right-j*d-b*y*k*pow(Q, -1, cp)) % c == 0
            stats["Kloosterman phase"] += 1
        assert max(inv.values()) <= b
        stats["lift count"] += 1
        stats["nontrivial reduction"] += b > 1


def costs(stats):
    for x, y, z, p, e in product((229990, 230010), (229990, 230010),
                                 (229990, 230010), (499990, 500000), (62490, 62500)):
        if not x <= y <= z:
            continue
        w, q = 1000000-x-y-z, p+e
        f = x+w-p
        h = 2*q+f-1000000
        spectral = (128*(q+f+3*x//2-1000000)+14*(f-39500)+7*(1000000+f)
                    +32*((1000000+f)//2-2*x))
        assert spectral < 128*20000
        assert 2*f+h-x < 15200 and f+h//2-x < -107000
        assert 4*f+2*h-2*x-39500+9000 < -200
        assert 2*f+2*h-2*x+20000 < -29000
        stats["balanced endpoints"] += 1


def finite():
    stats = Counter()
    labels(stats)
    reductions(stats)
    costs(stats)
    assert min(stats.values()) > 0
    print(dict(stats), flush=True)


if __name__ == "__main__":
    finite()
    run_lean(406, "QuotientTransfer", "RightProduct", "SplitCriteria",
             "BalancedCore", "BalancedProjection", "PrimitiveFourth", "DistinctFourth")
