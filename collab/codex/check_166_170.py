"""Finite arithmetic checks for notes 166–170. No third-party dependencies."""

from cmath import exp
from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm, pi


@lru_cache(None)
def divisors(number):
    return tuple(i for i in range(1, number + 1) if number % i == 0)


@lru_cache(None)
def mobius(number):
    if number == 1:
        return 1
    return -sum(mobius(d) for d in divisors(number) if d < number)


def phi(number):
    return sum(gcd(i, number) == 1 for i in range(number))


def check_mixed_centres():
    checked = 0
    for target in (120, 154, 210, 256):
        for tag in range(1, 16):
            for modulus in range(1, 20):
                common = gcd(tag, modulus)
                if target % common:
                    continue
                layer = gcd(modulus // common, target // common)
                reduced = modulus // (common * layer)
                step = tag * layer
                residue = (target // (common * layer)
                           * pow(tag // common, -1, reduced)) % reduced
                for e in range(1, 13):
                    quotient = e // gcd(e, step)
                    period = lcm(tag, modulus, e)
                    exact = sum(m % tag == 0 and m % e == 0 and
                                (target - m) % modulus == 0 for m in range(period))
                    predicted = (Fraction(1, step * reduced * quotient)
                                 if gcd(quotient, reduced) == 1 else 0)
                    assert Fraction(exact, period) == predicted
                    for prime in (23, 29):
                        for i in (1, 4, 13, 19):
                            n = step * i * prime
                            assert ((target - n) % modulus == 0) == (
                                (i * prime - residue) % reduced == 0)
                    checked += 1
    return checked


def check_mobius_layers():
    checked = 0
    for cutoff in (17, 31, 63, 110):
        for t in range(2, cutoff + 1):
            if not mobius(t):
                continue
            for m in range(1, 90):
                if gcd(t, m) > 1:
                    continue
                complete = sum(mobius(d) for d in divisors(t * m) if d <= cutoff)
                layers = sum(mobius(v) * sum(mobius(j) for j in divisors(m)
                                             if j <= cutoff // v) for v in divisors(t))
                assert complete == layers
                checked += 1
    return checked


def check_spillover():
    checked = 0
    for a in range(2, 26):
        for tag in range(1, 29):
            t0 = gcd(a, tag)
            b = tag // t0
            for s in range(1, 41):
                assert (a * s % tag == 0) == (s % b == 0)
                if s % b or any(s % p == 0 for p in (2, 3, 5)):
                    continue
                assert b == 1 or b > 5
                for sieve_divisor in (1, 2, 6, 10):
                    for q in (9, 28, 42):
                        g = gcd(b * sieve_divisor, q)
                        h = gcd(a, q // g)
                        assert gcd(a * b * sieve_divisor, q) == g * h
                        a0 = lcm(t0, h)
                        assert a % a0 == 0
                checked += 1
    return checked


def check_fourier():
    checked = 0
    for stride in range(1, 13):
        for d in range(1, 16):
            for s0 in range(stride):
                if gcd(s0, stride) > 1:
                    continue
                for numerator in range(d):
                    if gcd(numerator, d) > 1:
                        continue
                    total = sum(exp(2j * pi * numerator * j / d) for j in range(d)
                                if gcd(s0 + stride * j, stride * d) == 1)
                    prediction = abs(mobius(d)) if gcd(stride, d) == 1 else 0
                    assert abs(abs(total) - prediction) < 1e-10
                    checked += 1
    for b in (23, 29, 37):
        for root in range(b):
            for j in range(b):
                series = sum(exp(2j * pi * h * (j - root) / b) for h in range(1, b)) / b
                assert abs(series - ((j == root) - 1 / b)) < 1e-10
                checked += 1
    return checked


if __name__ == "__main__":
    print("mixed progression centres", check_mixed_centres())
    print("critical Mobius layers", check_mobius_layers())
    print("extra rough model rows", check_spillover())
    print("principal Fourier coefficients and exact rows", check_fourier())
