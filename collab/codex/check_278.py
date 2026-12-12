"""Auxiliary prime, CRT and norm checks in note 278."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

from check_277 import completion


def periods():
    # Grouping by i mod r can only decrease the CRT variance.
    us = [d*s for d, s in product((13, 17, 19), (23, 29, 31))]
    ok = strict = 0
    for q, r in product(range(2, 70), (2, 3, 5, 7, 11)):
        if gcd(q, r) > 1:
            continue
        units = [a for a in range(q*r) if gcd(a, q*r) == 1]
        table = Counter(u % (q*r) for u in us if gcd(u, q*r) == 1)
        mean = Q(sum(table.values()), len(units))
        rhs = sum((table[x]-mean)**2 for x in units)
        means = [Q(sum(table[x] for x in units if x % r == i)*(r-1),
                   len(units)) for i in range(r)]
        lhs = sum((table[x]-means[x % r])**2 for x in units)
        assert lhs <= rhs
        ok += 1
        strict += lhs < rhs
    assert strict
    return ok, strict


def two_moduli():
    cases = equal = unequal = overlap = lines = diags = completed = 0
    hs = [h for h in range(-5, 6) if h]
    for g, r, p, s, t in product(range(1, 7), (2, 3, 5), (2, 3, 5),
                                 (11, 13, 17, 19), (11, 13, 17, 19)):
        ell = gcd(r, p)
        u, v = r//ell, p//ell
        B, z = g*lcm(r, p), u*v*s*t
        assert B == lcm(g*r, g*p) == g*ell*u*v
        sols = [b for b in range(B) if (b*s-1) % (g*r) == (b*t-1) % (g*p) == 0]
        assert len(sols) == int((s-t) % (g*ell) == 0)
        cases += 1
        if not sols:
            continue
        equal += r == p
        unequal += r != p
        overlap += gcd(g, r*p) != 1
        b, = sols
        counts = Counter(u*h*t-v*j*s for h, j in product(hs, hs))
        assert counts[0] == int(s == t)*2*(5//max(u, v))
        assert max(counts.values()) <= (len(hs) if s == t else 1)
        lines += sum(counts.values())
        diags += counts[0]
        for c in (7, 8, 9, 25):
            if gcd(c, B*z) != 1:
                continue
            for d in range(B):
                cond = (d*s-c) % (g*r) == (d*t-c) % (g*p) == 0
                assert cond == ((d-c*b) % B == 0)
            for h, j in ((-3, 2), (1, 1)):
                k = u*h*t-v*j*s
                for y in range(1, c):
                    if gcd(y, c) != 1:
                        continue
                    d = y*B
                    orig = g*(r*h*pow(d*s, -1, c)-p*j*pow(d*t, -1, c))
                    assert (orig-k*pow(y*z, -1, c)) % c == 0
                # Compare with finite Fourier inversion, including nonsquarefree B.
                if c == 7 and B <= 36:
                    completion(c, B, b, z, k, 44)
                    completed += 1
    assert equal and unequal and overlap and completed
    return cases, equal, unequal, overlap, lines, diags, completed


def scales():
    rho = Q(2, 1000)
    worst = [Q(-1)]*5
    count = 0
    for ss, qq in product((199, 201), (537, 543)):
        s, q = Q(ss, 1000), Q(qq, 1000)
        # At the upper endpoint d=m there is no available power in m/d.
        for d in (Q(348, 1000), (1-s)/2):
            n = d+s
            m = 1-n
            f = n-q
            h = q-m
            assert Q(4, 1000) <= f <= Q(65, 1000)
            assert Q(84, 1000) <= h <= Q(145, 1000)
            for t, g in product((Q(0), rho), (Q(0), f-rho)):
                target = 2*d+3*s-g
                diag = g+rho+t+s+n+d-(g+rho+t)+h-t-target
                assert diag == g+h-s-t
                cost = rho+t+2*s+n-(g+rho)+h+(g+rho+t+s)/2-target
                assert cost == h+t+(g+rho+t+s)/2-d
                spec = Q(7, 64)*(1+f-g-rho)+cost
                assert spec <= -1+Q(7, 64)+(d+q)/2+2*s+3*rho/2
                values = [diag, spec, Q(7, 32)*(h+t+s)-h, rho-f, n/2-m]
                worst = list(map(max, worst, values))
                count += 1
    assert worst[0] == -rho
    assert worst[1] <= -Q(13625, 1000000)
    assert worst[2] <= -Q(7875, 1000000)
    assert worst[3] <= -rho and worst[4] <= -Q(97, 1000)
    return count, *(str(w) for w in worst)


if __name__ == "__main__":
    print("CRT variances", periods())
    print("two auxiliary primes", two_moduli())
    print("bounds", scales())
