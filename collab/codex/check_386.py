"""Exact phase, length and continuous range checks for notes 385--386."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm
from random import Random

from check_296 import run_lean


def sf(n):
    return all(n % (p*p) for p in range(2, n+1) if p*p <= n)


def inv(n, m):
    return pow(n, -1, m)


def phases(stats):
    rng = Random(385)
    left = [n for n in range(1, 61) if sf(n) and 30 % n == 0]
    right = [n for n in range(1, 145) if sf(n) and 1001 % n == 0]
    for _ in range(90000):
        u, v = rng.choices(left, k=2)
        i, j = rng.choices(right, k=2)
        c, d = rng.randint(1, 100), rng.randint(1, 100)
        g, a = gcd(u, v), gcd(i, j)
        z, V = lcm(u, v), lcm(i, j)
        assert (gcd(u*d, i*c) == gcd(v*d, j*c) == 1) == (gcd(d*z, c*V) == 1)
        stats['units'] += 1
        if gcd(d*z, c*V) != 1:
            continue
        m = g*a
        s, t = (u*i)//m, (v*j)//m
        assert s*t*m == z*V and gcd(s, t) == gcd(s*t, m) == 1
        assert sf(s*t*m)
        h1, h2 = rng.sample([n for n in range(-11, 12) if n], 2)
        if rng.randrange(12) == 0:
            h1, h2 = s, t
        k = h1*t-h2*s
        raw = h1*(V//i)*inv(d*u, i*c)-h2*(V//j)*inv(d*v, j*c)
        combined = k*inv(d*z, c*V)
        assert (raw-combined) % (c*V) == 0
        assert gcd(k, V) <= a*gcd(h1, i//a)*gcd(h2, j//a)
        stats['combined'] += 1
        stats['zero'] += int(k == 0)
        stats['both_shared'] += int(g > 1 and a > 1)
        stats['level_intersection'] += int(gcd(c, V) > 1)
        r = rng.randint(-13, 13)
        t0 = gcd(r, s)
        p = s//t0
        v0 = 17*19
        assert gcd(v0, z*V) == 1
        assert gcd(p, m*t0*t) == 1
        numerator = (r//t0)*v0*inv(t, p)
        assert inv(numerator*(m*t0*t), p) == inv(m*t0*v0*(r//t0), p)
        stats['dual_nonunit'] += int(1 < t0 < s)
        stats['trivial_twist'] += int(p == 1)


def costs(stats):
    rng = Random(386)
    scale = 100000
    samples = [(21850, 21860, 21870, 34420, 50000, 6250),
               (18500, 20500, 26500, 34500, 50000, 6250),
               (13938, 25142, 26500, 34420, 50000, 6250),
               (17200, 17229, 26500, 39071, 50000, 6250)]
    for _ in range(45000):
        q = rng.choice((52900, 56250, rng.randint(52900, 56250)))
        e = rng.randint(q-50000, 6250)
        w = rng.choice((34420, 36500, rng.randint(34420, 39100)))
        x = rng.randint(13938, 21860)
        hi = (scale-x-w)//2
        if x > hi:
            continue
        y = rng.randint(x, hi)
        z = scale-x-y-w
        if z > 26500 or y+w > 60000 or (w > 36500 and y+w > q+50):
            continue
        if max(x+w, y+z) <= q+21:
            samples.append((x, y, z, w, q-e, e))
    for row in samples:
        x, y, z, w, p, e = [F(v, scale) for v in row]
        q = p+e
        h = q-w
        assert x+y+z+w == 1 and x <= y <= z <= F(265, 1000)
        assert w <= F(391, 1000) and F(3442, 10000) <= w
        assert max(x+w, y+z) <= q+F(21, scale)
        if w <= F(365, 1000) and 3*z+h <= F(9997, 10000):
            beta = z
            stats['z'] += 1
        elif w <= F(365, 1000) and y+w >= q+F(5, 10000):
            beta = y
            stats['y'] += 1
        else:
            beta = x+e
            stats['x_plus_e'] += 1
        assert F(1, 10) <= h <= beta-F(2, 10000)
        assert q+w < 1 and 2*h < q and beta <= F(3, 10)
        delta = max(0, F(1, 4)-beta)
        charge = max(0, beta+2*w-1)
        assert 3*beta+h-1+2*delta+charge <= -F(2, 10000)
        stats['length_loss'] += int(charge > 0)
        stats['old_generic_fails'] += int(3*beta+h-1+F(7, 96)+F(4, 3)*delta >= 0)
        for _ in range(3):
            # All logarithmic variables except log gamma are nonnegative.
            m, d, a, v0, ng = (F(rng.randrange(2000), 1000) for _ in range(5))
            l, r, xi = -ng, beta-h, q+w-1
            X = l+r+v0+r-m-d
            J = xi+r+v0+l-a-d
            theta = F(7, 64)
            assert -2*theta*l-d-r-2*v0+min(0, X)+max(0, J) <= 0
            assert (1-2*theta)*l-d-v0+max(0, J) <= max(0, xi+r)
            stats['short_long'] += 1


if __name__ == "__main__":
    counts = Counter()
    phases(counts)
    costs(counts)
    print(dict(counts), flush=True)
    for name in ('zero', 'both_shared', 'level_intersection', 'dual_nonunit',
                 'trivial_twist', 'z', 'y', 'x_plus_e', 'length_loss',
                 'old_generic_fails'):
        assert counts[name] > 0
    run_lean(386, "FreeSlot")
