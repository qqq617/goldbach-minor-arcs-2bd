#!/usr/bin/env python3
"""Finite factored outer lift and exact frame checks; not a spectral proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, isqrt
from random import Random


def progression(A, B, M):
    d = gcd(A, M)
    if B % d:
        return None
    step = M//d
    return ((B//d)*pow(A//d, -1, step) % step if step > 1 else 0, step)


def check_progressions():
    rng = Random(67148)
    ct = leaves = pref = 0
    for _ in range(10000):
        a, e, q0, d, U, t = (rng.randrange(1, 30) for _ in range(6))
        L = U*t
        if gcd(q0*d, L) != 1:
            continue
        c1, c2 = rng.randrange(q0), rng.randrange(d)
        aa = a*e
        p1, p2 = progression(aa, c1, q0), progression(aa, c2, d)
        for V in range(1, 75):
            actual = aa*V % q0 == c1 and aa*V % d == c2
            solved = (p1 is not None and p2 is not None
                      and V % p1[1] == p1[0] and V % p2[1] == p2[0])
            assert actual == solved
            ct += 1
            if actual:
                step = lcm(p1[1], p2[1])
                assert gcd(step, L) == 1
                if gcd(aa*V, L) != 1:
                    leaves += 1
                    continue
                assert gcd(aa, L) == 1
                V0 = F(1, 2)*L
                assert F(V0, step*L)*F(step*L, V0) == 1
                pref += 1
    return ct, leaves, pref


def check_two_factor_line():
    rng = Random(118721)
    cells = shared = 0
    for _ in range(15000):
        a = rng.choice((2, 3, 5))
        g, e, V = (rng.randrange(1, 24) for _ in range(3))
        u = e*V
        w = rng.randrange(7, 260)
        v = w+a*g*u
        A = rng.randrange(10, 4100)
        if gcd(v, w) != 1 or gcd(A*a*g, v*w*u) != 1:
            continue
        v0 = v % V
        y0 = A*pow(v0, -1, V) % V if V > 1 else 0
        y = (A*pow(v, -1, u) % u if u > 1 else 0) + 5*u
        assert (y-y0) % V == 0
        mu, m = (v-v0)//V, (y-y0)//V
        Z = (v0*y0-A)//V + mu*y0 + m*v0 + V*mu*m
        assert v*y-A == V*Z and Z % e == 0
        z, zp = Z//e, (w*y-A)//u
        assert w*y-A == u*zp
        assert z-zp == a*g*y
        j = rng.randrange(-18, 19)
        Y = y+u*j
        ZZ = (v*Y-A)//V
        assert ZZ == Z+v*e*j and ZZ % e == 0
        assert (Y-y0)//V == m+e*j
        assert ((-((v0*y0-A)//V+mu*y0))*pow(v, -1, e) % e if e > 1 else 0) == m % e
        cells += 1
        shared += int(gcd(e, V) > 1)
    assert shared > 0
    return cells, shared


def check_frame():
    R = lambda z: F(z, 1000000)
    vals = []
    rs = ((149950, 150050), (259950, 260050), (199815, 200060),
          (499950, 500000), (62450, 62500))
    for ints in product(*rs):
        x, y, d, pi, eta = map(R, ints)
        q = pi+eta
        n, c = x+y, x+y+d
        f, h = c-q, c+q-1
        V = pi-d
        B = V+eta
        assert B == q-d
        assert 2*R(18000) < f < R(133600)
        assert c+R(18000) < F(2, 3)
        assert R(19000) < d
        vals.append((3*c/2-1, 3*c/2-1+eta, n-V, 1-n-V,
                     f/2+h-3*d/2, f/2+2*h-n/2-d,
                     h-2*d, f+2*h+c/2-n-2*d,
                     2*(h-d)+R(54500), h-d, -d))
    cols = list(zip(*vals))
    maxima = tuple(max(col) for col in cols)
    assert maxima == tuple(map(R, (-84760, -22260, 110210, 290210,
                                    -103600, -35960, -227215, -112160,
                                    -300, -27400, -199815)))
    assert (min(cols[2]), min(cols[3])) == (R(109715), R(289715))
    return len(vals), tuple(float(v) for v in maxima)


if __name__ == "__main__":
    print("progression, forbidden leaves, exact prefactors:", check_progressions())
    print("factored lines and shared-factor lines:", check_two_factor_line())
    print("closed frame:", check_frame())
