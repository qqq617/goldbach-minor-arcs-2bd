"""Exact CRT, marking and signed-row checks for note 257. Run with Python 3."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, lcm, prod

from check_254 import mobius, phi, prime_factors
from check_256 import divisors


def check_periods():
    moduli = (3, 4, 6, 8, 9, 12, 15, 18, 25, 27)
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23)
    kernels = phases = noncoprime = cross = 0
    for q1, q2, shift in product(moduli, moduli, (10, 91, 1282)):
        if gcd(shift, q1*q2) != 1:
            continue
        delta, period = gcd(q1, q2), lcm(q1, q2)
        k1, k2 = q1 // delta, q2 // delta
        for p1, p2 in product(primes, repeat=2):
            if gcd(p1, shift*q1) != 1 or gcd(p2, shift*q2) != 1:
                continue
            compatible = (p1-p2) % delta == 0
            total = 0
            hits = []
            for m in range(period):
                hit1 = (m*p1-shift) % q1 == 0
                hit2 = (m*p2-shift) % q2 == 0
                first = phi(q1)*hit1 - (gcd(m, q1) == 1)
                second = phi(q2)*hit2 - (gcd(m, q2) == 1)
                total += first * second
                if hit1 and hit2:
                    hits.append(m)
            assert len(hits) == int(compatible)
            assert Fraction(total, phi(q1)*phi(q2)) == int(compatible) - Fraction(1, phi(delta))
            kernels += 1
            if compatible and p1 != p2:
                f = (p1-p2) // delta
                inverse = pow(p2*k1, -1, p1*k2)
                exact = Fraction(hits[0], period)
                dual = Fraction(shift, delta*p1*k1*k2) + Fraction(shift*f*inverse, p1*k2)
                assert (exact-dual).denominator == 1
                phases += 1
                noncoprime += gcd(delta, k1*k2) > 1
                cross += k2 % p1 == 0 or k1 % p2 == 0
    assert noncoprime and cross
    return kernels, phases, noncoprime, cross


MARKS = (3, 5, 7)
SLOTS = (range(2, 12), range(2, 10), range(4, 26))


@cache
def marked(x):
    return tuple(p for p in MARKS if x % p == 0)


@cache
def additive_weight(n):
    # An exact completely additive test weight in place of log(x1).
    if n == 1:
        return 0
    p = prime_factors(n)[0]
    return p + additive_weight(n // p)


def mark_weight(t):
    return Fraction(1, 1 + len(marked(t)))


def split_left():
    raw, clean, corrected, lifted = Counter(), Counter(), Counter(), Counter()
    square_rows = 0
    for a, x1, x2, x3 in product((11, 13), *SLOTS):
        xs = (x1, x2, x3)
        n = a * prod(xs)
        weight = additive_weight(x1)
        raw[n] += weight
        index = next((i for i, x in enumerate(xs) if marked(x)), None)
        if index is None:
            clean[n] += weight
            continue
        x = xs[index]
        multiplicity = sum(mark_weight(x // p) for p in marked(x))
        if all(x % (p*p) for p in marked(x)):
            assert multiplicity == 1
        if multiplicity != 1:
            assert any(n % (p*p) == 0 for p in MARKS)
            square_rows += 1
        corrected[n] += weight * (1-multiplicity)
    # Regenerate the marked rows by the independent variable p and its complementary factor.
    for index, slot in enumerate(SLOTS):
        for p, t in product(MARKS, range(1, max(slot)+1)):
            if p*t not in slot:
                continue
            axes = [range(1) if j == index else axis for j, axis in enumerate(SLOTS)]
            for a, *xs in product((11, 13), *axes):
                if any(marked(x) for x in xs[:index]):
                    continue
                xs[index] = t
                n = p * a * prod(xs)
                weight = additive_weight(xs[0]) + (additive_weight(p) if index == 0 else 0)
                lifted[n] += mark_weight(t) * weight
    for n in set(raw) | set(lifted):
        assert raw[n] == clean[n] + lifted[n] + corrected[n]
    assert square_rows > 0
    return raw, clean, lifted, corrected, square_rows


def check_signed_rows(raw, clean, lifted, corrected):
    count = shared = 0
    for shift, b in product((862, 1282, 2542, 8192), (7, 9, 15, 21, 25, 27, 35)):
        if gcd(shift, b) != 1:
            continue
        lo, hi = 2 + b % 4, 16 + b % 8
        direct = 0
        pieces = [Fraction() for _ in range(4)]
        for n, w in raw.items():
            if not (shift // 7 < n <= shift-shift // 11 and gcd(n, shift) == 1):
                continue
            if (shift-n) % b == 0:
                es = [e for e in divisors((shift-n)//b) if lo < e <= hi]
                direct += w * sum(mobius(e) for e in es)
                shared += sum(bool(mobius(e)) and gcd(e, b) > 1 for e in es)
            for e in range(lo+1, hi+1):
                if gcd(e, shift) != 1:
                    continue
                q = e*b
                truth = int(n % q == shift % q)
                centre = Fraction(int(gcd(n, q) == 1), phi(q))
                pieces[0] += clean[n] * mobius(e) * truth
                pieces[1] += lifted[n] * mobius(e) * (truth-centre)
                pieces[2] += lifted[n] * mobius(e) * centre
                pieces[3] += corrected[n] * mobius(e) * truth
        assert direct == sum(pieces)
        count += 1
    assert shared > 0
    return count, shared


def check_parameters():
    f = Fraction
    theta, lam = f(2573, 5000), f(1, 4000)
    assert 33*theta + 36*lam == f("16.9908") < 17
    assert 15*(theta+lam) == f("7.72275") < 8
    for b, a in product(map(f, (".448", ".452")), map(f, (".099", ".101"))):
        assert (4-7*b-5*a)/8 < f(1, 2)-b < f(1, 16)
        assert f(".03") < f(1, 2)-b and b+f(1, 16) < theta
        assert b+f(1, 16) < f(".9")*2*f(".299")


if __name__ == "__main__":
    print("Period kernels, CRT phases, overlapping gcd powers, crossed primes:", *check_periods())
    raw, clean, lifted, corrected, square_rows = split_left()
    print("Regrouped mother integers and nonzero square corrections:", len(raw), square_rows)
    signed = check_signed_rows(raw, clean, lifted, corrected)
    print("Signed windows and solutions with a shared modulus prime:", *signed)
    check_parameters()
    print("Dispersion, sieve and physical endpoint margins checked with exact fractions.")
