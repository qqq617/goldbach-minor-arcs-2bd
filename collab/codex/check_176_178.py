"""Check the shift grouping, divisor expansion and zero-kernel normalization."""

import argparse
from bisect import bisect_left, bisect_right
from cmath import exp as cexp
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import cos, factorial, fsum, gcd, log, log1p, pi, prod, sin, sqrt
from pathlib import Path
from urllib.request import urlopen

from check_172_175 import factor, mobius, primes_through


def check_shift_groups():
    powers = {b for b in range(12, 54) if len(factor(b)) == 1}
    shifts = range(-2, 3)
    total = 0
    for m in range(390, 963):
        direct = {r: set() for r in shifts}
        for j in range(1, m // 10 + 1):
            rows = [(m - b * j, b) for b in powers if m - b * j in shifts]
            assert len(rows) <= 1
            for r, b in rows:
                direct[r].add((b, j))
        for r in shifts:
            by_divisors = {(b, (m - r) // b) for b in powers if (m - r) % b == 0}
            assert direct[r] == by_divisors
            total += len(by_divisors)
    return total


def check_diagonal():
    primes = primes_through(41)
    cutoff = 5
    marker_primes = [b for b in primes if 7 < b <= 41]
    count = 0
    for a_total in range(240, 481, 8):
        weights = {n: (n % 7 - 3) * (n % 11 - 5) for n in range(1, a_total)}
        for b in marker_primes:
            direct = sum(weights[a_total - m] * -sum(
                mobius(e) for e in range(1, cutoff + 1) if m % e == 0)
                for m in range(b, a_total, b))
            for threshold in (0, 23, 51, 98, 205):
                pieces = [0, 0]
                for e in range(1, cutoff + 1):
                    q = b * e
                    pieces[q > threshold] -= mobius(e) * sum(
                        weights[a_total - m] for m in range(q, a_total, q))
                assert sum(pieces) == direct
                count += 1
    return count


def check_gram():
    primes = [17, 19, 23, 29]
    weights = [2, 3, 1, 4]
    shifts = range(-7, 8)
    diagonal = sum(p * w * w for p, w in zip(primes, weights))
    common = sum(w * w for w in weights)
    worst = 0.0
    for r in shifts:
        for s in shifts:
            real = fsum(w*w*cos(2*pi*(r-s)*u/p) for p, w in zip(primes, weights)
                        for u in range(1, p))
            expected = (diagonal if r == s else 0) - common
            worst = max(worst, abs(real - expected))
    assert worst < 1e-9
    return len(shifts)**2


@cache
def phi(v):
    return prod((p - 1) * p**(k - 1) for p, k in factor(v).items())


def local_component(p, n, a_total):
    return int((a_total - n) % p == 0) - Fraction(int(n % p != 0), p - 1)


def check_primitive_expansion():
    expansions = primitive_products = 0
    for a_total in (60, 84, 90, 126, 210):
        for n in range(1, a_total):
            m = a_total - n
            for cutoff in (1, 5, 9, 18):
                actual = -sum(mobius(e) for e in range(1, cutoff + 1) if m % e == 0)
                expanded = 0
                for g in range(1, cutoff + 1):
                    if gcd(a_total, n) % g or not mobius(g):
                        continue
                    for d in range(1, cutoff // g + 1):
                        if gcd(d, a_total) != 1 or not mobius(d):
                            continue
                        local = prod(local_component(p, n, a_total) for p in factor(d))
                        inner = sum(Fraction(mobius(h), phi(h))
                                    for h in range(1, cutoff // (g*d) + 1)
                                    if gcd(h, a_total*n*d) == 1)
                        expanded -= mobius(g)*mobius(d)*local*inner
                        if g == 1 and cutoff == 18:
                            b = 19
                            modulus = b*d
                            divisors = [v for v in range(1, gcd(modulus, m) + 1)
                                        if gcd(modulus, m) % v == 0]
                            numerator = sum(mobius(modulus // v)*phi(v) for v in divisors)
                            primitive = (Fraction(numerator, phi(modulus))
                                         if gcd(n, modulus) == 1 else 0)
                            assert local_component(b, n, a_total)*local == primitive
                            primitive_products += 1
                assert actual == expanded
                expansions += 1
    return expansions, primitive_products


def check_euler_factors():
    count = 0
    for forbidden in (1, 2, 6, 35, 210, 2021):
        for n in range(1, 131):
            coefficient = 0
            for v in range(1, n + 1):
                if n % v:
                    continue
                correction = prod(Fraction(1, p**k) if forbidden % p == 0
                                  else Fraction(-1, (p - 1)*p**k)
                                  for p, k in factor(v).items())
                coefficient += correction * Fraction(mobius(n // v), n // v)
            expected = Fraction(mobius(n), phi(n)) if gcd(n, forbidden) == 1 else 0
            assert coefficient == expected
            count += 1
    return count


class BoxWindow:
    """Convolution of centered uniform densities, translated by center."""

    def __init__(self, center, widths):
        self.center = center
        self.widths = widths
        self.radius = sum(widths) / 2
        self.degree = len(widths) - 1
        self.normalization = factorial(self.degree) * prod(widths)
        self.knots = [(sum(part), (-1)**k) for k in range(len(widths) + 1)
                      for part in combinations(widths, k)]

    def value(self, x):
        t = self.radius - abs(x - self.center)
        if t <= 0:
            return 0.0
        return fsum(sign * (t - knot)**self.degree for knot, sign in self.knots
                    if t > knot) / self.normalization

    def fourier(self, t):
        if t == 0:
            return 1.0
        return cexp(-2j*pi*self.center*t) * prod(
            sin(pi*w*t)/(pi*w*t) for w in self.widths)


def check_zero_table(zeros):
    if len(zeros) < 2 or abs(zeros[0] - 14.134725142) > 1e-7:
        raise ValueError("Supply consecutive positive zeros starting with the first.")
    if any(x >= y for x, y in zip(zeros, zeros[1:])):
        raise ValueError("The ordinates must be strictly increasing in this table.")
    windows = [BoxWindow(7/16, (1/8,)*4), BoxWindow(5/4, (1, 1, 1/16, 1/16))]
    errors = [0.0, 0.0]
    compared = 0
    for b in (5, 7, 8, 10):
        factors = factor(b)
        mangoldt = log(next(iter(factors))) if len(factors) == 1 else 0.0
        j = 113
        for r in (-3, -1, 0, 1, 3):
            m = b*j + r
            scale = 2*pi*m
            log_ratio = log(m/j)
            frequency = -m*log1p(-r/m)
            for i, window in enumerate(windows):
                upper = (window.center + window.radius)*scale
                if zeros[-1] < upper:
                    raise ValueError("Insufficient ordinates for the entire test window.")
                start = bisect_left(zeros, (window.center - window.radius)*scale)
                stop = bisect_right(zeros, upper)
                terms = [window.value(t/scale)*cexp(-1j*t*log_ratio) for t in zeros[start:stop]]
                observed = complex(fsum(z.real for z in terms), fsum(z.imag for z in terms))
                observed /= sqrt(m*j)
                predicted = -mangoldt * sqrt(m/(b*j)) * window.fourier(frequency)
                errors[i] = max(errors[i], abs(observed-predicted))
                compared += 1
    assert max(errors) < 3e-4, errors
    return compared, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--zeros", type=Path, help="Local zero table, one ordinate per line")
    choice.add_argument("--lmfdb", action="store_true", help="Read 20,000 indexed zeros from LMFDB")
    args = parser.parse_args()
    print("Shift-group labels:", check_shift_groups())
    print("Diagonal modulus splits:", check_diagonal())
    print("Gram entries:", check_gram())
    print("Cofactor expansions and primitive products:", *check_primitive_expansion())
    print("Euler product coefficients:", check_euler_factors())
    if args.zeros or args.lmfdb:
        if args.zeros:
            zeros = [float(t) for t in args.zeros.read_bytes().split()]
        else:
            url = "https://www.lmfdb.org/zeros/zeta/list?N=1&limit=20000&fmt=plain"
            with urlopen(url, timeout=45) as response:
                table = [line.split() for line in response if line.strip()]
            if [int(row[0]) for row in table] != list(range(1, 20001)):
                raise ValueError("Incomplete or nonconsecutive LMFDB table.")
            zeros = [float(row[1]) for row in table]
        rows, discrepancies = check_zero_table(zeros)
        print("Comparisons with ordinates:", rows)
        print("Maximum absolute discrepancies:", *(f"{d:.4g}" for d in discrepancies))
