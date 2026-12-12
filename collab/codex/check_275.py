"""Finite completion, two-prime phases, and range checks for note 275."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

from check_254 import root


def check_completion():
    # Finite Fourier inversion sign and the inverse of z; include square z.
    count = squares = 0
    for c, z, A, y in product(range(2, 26), (7*11, 7**2, 11**2), (6, 10), (-13, -1, 1, 9)):
        if gcd(c, z) != 1:
            continue
        weights = [((3*d+1)**2 % 17)-9 for d in range(c)]
        units = [d for d in range(c) if gcd(c, d) == 1]
        direct = sum(weights[d]*root(c, A*y*pow(z*d, -1, c) % c) for d in units)
        completed = 0j
        for m in range(c):
            hat = sum(weights[d]*root(c, -m*d % c) for d in range(c))
            kl = sum(root(c, (A*y*pow(z, -1, c)*pow(d, -1, c)+m*d) % c) for d in units)
            completed += hat*kl/c
        assert abs(completed-direct) < 1e-9
        count += 1
        squares += z != 77
    return count, squares


def check_low_frequency():
    ss = (11, 13, 17, 19)
    H = 5
    freq = [h for h in range(-H, H+1) if h]
    table = Counter()
    equal = zero = total = 0
    for s, t, f, h, k in product(ss, ss, (1, 2, 3, 4), freq, freq):
        y = f*(h*t-k*s)
        if y == 0:
            assert h == k and s == t
            zero += 1
        elif s != t:
            table[s*t, y, f] += 1
        else:
            equal += 1
        c, d, A = 29, 5, 42
        orig = Q(A*f*(h*pow(d*s, -1, c)-k*pow(d*t, -1, c)), c)
        assert (orig-Q(A*y*pow(s*t*d, -1, c), c)).denominator == 1
        total += 1
    assert max(table.values()) <= 2
    assert zero == len(ss)*4*2*H
    windows = 0
    for s, t, f, h, K in product(ss, ss, (1, 2, 3, 4), freq, (1, 2, 8, 16, 32, 64, 128)):
        count = sum(0 < abs(f*(h*t-k*s)) <= K for k in freq)
        assert count <= 1+2*K//(f*s)
        windows += 1
    return total, equal, zero, windows


def check_ranges():
    worst = [Q(-10)]*3
    count = 0
    for u, p, s in product((317, 384), (308, 312), (229, 231)):
        u, p, s = (Q(x, 1000) for x in (u, p, s))
        h = u+p+2*s-1
        f = u-p
        assert Q(83, 1000) <= h <= Q(158, 1000) and h < s
        assert f+h-s == 2*u+s-1
        assert f+2*h+s-2*u == u+p+5*s-2
        assert f+2*h-u-s < -Q(1, 10)
        for i, v in enumerate((f+h-s, Q(7, 32)*(f+h+s)-h,
                               -2+Q(7, 64)+Q(1, 4)+u+p+4*s)):
            worst[i] = max(worst[i], v)
        count += 1
    # The paper bounds sigma separately in K0 and H. The joint maximum is lower.
    assert worst == [-Q(1, 1000), -Q(409, 32000), -Q(33, 1600)]
    assert worst[1] <= -Q(367, 32000)
    return count, *(str(v) for v in worst)


def check_triples():
    first = mixed = residual = 0
    for a in range(199, 202):
        for x in range(135, 268):
            for y in range(x, 401):
                z = 1000-a-x-y
                if not y <= z < x+y:
                    continue
                if z <= 384:
                    assert 266 <= z <= 384
                    first += 1
                elif x <= 183:
                    assert 333 < a+x <= 384
                    mixed += 1
                else:
                    assert y < 234 and 384 < z < 401
                    residual += 1
    assert first and mixed and residual
    return first, mixed, residual


if __name__ == "__main__":
    print("Completed sums, square levels:", *check_completion())
    print("Phases, equal nonzero, diagonal, low frequency intervals:", *check_low_frequency())
    print("Range tests, largest normalized exponents:", *check_ranges())
    print("Triple grid, largest, mixed and residual:", *check_triples())
