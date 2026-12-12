"""Exact finite models for the full windows in note 269."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm

from check_254 import mobius, prime_factors
from check_256 import divisors
from check_258 import prefix, prime


def check_convolution():
    left = (23, 29, 31, 37)
    right = (41, 43, 47, 53, 59)
    long_primes = [v for v in range(61, 200) if prime(v)]
    # On an even shift c is odd. Include an odd squarefree product such as 15.
    bound, low, high = 6800, 10, 21
    right_weights = [Counter() for _ in range(bound + 1)]
    for b in right:
        for e in range(low + 1, high + 1):
            for m in range(b*e, bound + 1, b*e):
                right_weights[m][b] += mobius(e)
    direct, convolution = Counter(), Counter()
    for shift in range(4004, bound + 1, 26):
        interval = range(shift // 10 + 1, shift - shift // 10)
        for a, v in product(left, long_primes):
            n, m = a*v, shift-a*v
            if n not in interval:
                continue
            for b in right:
                if m % b == 0 and shift % b != 0:
                    c = m // b
                    direct[shift, b, v] += prefix(c, high) - prefix(c, low)
            for b, weight in right_weights[m].items():
                convolution[shift, b, v] += weight
    assert direct == convolution
    assert any(v > 0 for v in direct.values()) and any(v < 0 for v in direct.values())
    return sum(v != 0 for v in direct.values())


def ramanujan(q, n):
    return sum(d * mobius(q // d) for d in divisors(gcd(q, n)))


def check_rational_arcs():
    identities = 0
    for low, high in ((0, 12), (4, 27), (10, 11), (15, 15)):
        coeff = [sum((Fraction(mobius(e), e) for e in range(low + 1, high + 1) if e % q == 0),
                     Fraction()) for q in range(1, high + 1)]
        for m in range(-100, 101):
            lhs = sum(value * ramanujan(q, m) for q, value in enumerate(coeff, 1))
            assert lhs == sum(mobius(e) for e in range(low + 1, high + 1) if m % e == 0)
            identities += 1
    spacing = 0
    for q in range(2, 20):
        for r in range(q):
            if gcd(q, r) != 1:
                continue
            for b, e in product((23, 29, 31), range(3, 12)):
                assert (b*e % q == 0) == (e % q == 0)
                if e % q == 0:
                    continue
                residue = Fraction(r*b*e, q) % 1
                distance = min(residue, 1-residue)
                for direction in (-1, 1):
                    perturbed = (residue + Fraction(direction*b*e, 2*q*31*11)) % 1
                    assert min(perturbed, 1-perturbed) >= distance / 2
                    spacing += 1
    return identities, spacing


def check_composite_support():
    cases = cancelled = surviving_semiprimes = 0
    for cutoff in range(2, 28):
        for v in range(cutoff*cutoff + 1, 2600):
            factors = prime_factors(v)
            if prime(v):
                assert prefix(v, cutoff) == 1
                continue
            largest = factors[-1]
            weight = prefix(v, cutoff)
            if largest*cutoff >= v:
                assert weight == 0
                cancelled += 1
            elif prime(v // largest):
                assert v // largest > cutoff and weight == 1
                surviving_semiprimes += 1
            cases += 1
    assert cancelled > 0 and surviving_semiprimes > 0
    return cases, cancelled, surviving_semiprimes


def check_prime_transfer():
    full, primes, residual = Counter(), Counter(), Counter()
    for shift in range(6002, 14001, 102):
        for a, b in product((23, 29, 31), (37, 41, 43)):
            block = 1 << (b.bit_length()-1)
            cutoff = shift // (2*a*block)
            for v in range(max(cutoff*cutoff+1, shift // (8*a) + 1), (7*shift-1) // (8*a) + 1):
                m = shift-a*v
                if m % b or gcd(a*v, shift) != 1 or min(prime_factors(v)) <= 3:
                    continue
                c = m // b
                w = prefix(c, 21) - prefix(c, 10)
                key = (shift, b, v)
                full[key] += w*prefix(v, cutoff)
                if prime(v):
                    primes[key] += w
                elif max(prime_factors(v))*cutoff < v:
                    residual[key] += w*prefix(v, cutoff)
    assert all(full[key] == primes[key] + residual[key] for key in full.keys() | primes.keys() | residual.keys())
    hits = tuple(sum(x != 0 for x in values.values()) for values in (primes, residual))
    assert all(hits)
    return hits


def check_progressions():
    cases = hits = shared_hits = 0
    for shift, a, d, h in product((4004, 8190, 16384), (5, 13, 17), (1, 3, 5, 7, 13), (1, 3, 5)):
        q = a*lcm(d, h)
        if gcd(q, shift) > 1:
            continue
        for g, b, e in product([g for g in (1, 2, 4, 7) if shift % g == 0], (23, 29), (3, 5, 6, 7)):
            if gcd(b*e, shift*q) > 1:
                continue
            residue = shift * pow(g*b*e, -1, q) % q
            for u in range(1, (shift - 1) // (g*b*e) + 1):
                n = shift-g*b*e*u
                direct = n % a == 0 and (n // a) % d == 0 and (n // a) % h == 0
                assert direct == (u % q == residue)
                cases += 1
                hits += direct
                shared_hits += direct and gcd(a, lcm(d, h)) > 1
    assert hits and shared_hits
    return cases, hits, shared_hits


def check_determinants():
    diagonal = off_diagonal = 0
    for q, H, E in product((12, 25, 35, 42, 55, 91), (2, 5), (4, 9)):
        es = [e for e in range(E + 1, 2*E + 1) if gcd(e, q) == 1]
        js = [j for j in range(-H, H+1) if j]
        factorisations = Counter(j*e for j, e in product(js, es))
        dets = Counter()
        for j, k, e, f in product(js, js, es, es):
            delta = j*f-k*e
            assert gcd(delta, q) == gcd(j*pow(e, -1, q) - k*pow(f, -1, q), q)
            dets[delta] += 1
        assert dets[0] == sum(n*n for n in factorisations.values())
        for divisor in divisors(q):
            ordered = sum(rx*ry for x, rx in factorisations.items() for y, ry in factorisations.items()
                          if x != y and (x-y) % divisor == 0)
            assert ordered == sum(count for delta, count in dets.items() if delta and delta % divisor == 0)
        diagonal += dets[0]
        off_diagonal += sum(dets.values()) - dets[0]
    return diagonal, off_diagonal


if __name__ == "__main__":
    print("Nonzero signed logarithm labels in convolution:", check_convolution())
    print("Ramanujan identities and rational perturbations:", *check_rational_arcs())
    print("Composite cases, zero tails, surviving semiprimes:", *check_composite_support())
    print("Nonzero prime and composite labels in the transfer:", *check_prime_transfer())
    print("Congruence tests, true rows, shared factors with a:", *check_progressions())
    print("Diagonal and off-diagonal determinant labels:", *check_determinants())
