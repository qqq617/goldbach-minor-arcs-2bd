"""Finite algebra checks for 172–174 and independent Fourier-sign checks for 175."""

from bisect import bisect_right
from cmath import exp as cexp
from fractions import Fraction
from math import exp, gcd, isqrt, log1p, pi, prod


def factor(n):
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        factors[n] = 1
    return factors


def primes_through(bound):
    return [p for p in range(2, bound + 1) if factor(p) == {p: 1}]


def mobius(n):
    factors = factor(n)
    return 0 if any(v > 1 for v in factors.values()) else (-1) ** len(factors)


def ramanujan(q, m):
    return sum(d * mobius(q // d) for d in range(1, gcd(q, m) + 1)
               if q % d == 0 and m % d == 0)


def check_crt():
    cutoff = 12
    short = {s: sum(Fraction(mobius(e), e) for e in range(s, cutoff + 1, s))
             for s in range(1, cutoff + 1)}
    crt_pairs = weighted_checks = 0
    for b in (13, 17, 19, 23):
        for s in short:
            q = b * s
            pairs = {(s * u + b * v) % q: (u, v)
                     for u in range(1, b) for v in range(s) if gcd(v, s) == 1}
            assert set(pairs) == {h for h in range(q) if gcd(h, q) == 1}
            for h, (u, v) in pairs.items():
                assert (Fraction(h, q) - Fraction(u, b) - Fraction(v, s)).denominator == 1
                assert h * pow(s, -1, b) % b == u
                crt_pairs += 1
        for q0 in (0, b, 3 * b - 1, 3 * b, b * cutoff):
            kept = [s for s in short if b * s > q0]
            for m in range(1, 181):
                lhs = -sum(short[s] * ramanujan(b * s, m) for s in kept)
                rhs = -ramanujan(b, m) * sum(short[s] * ramanujan(s, m) for s in kept)
                assert lhs == rhs
                if q0 == 0:
                    trunc = -sum(mobius(e) for e in range(1, cutoff + 1) if m % e == 0)
                    assert rhs == trunc * ramanujan(b, m)
                weighted_checks += 1
    return crt_pairs, weighted_checks


def check_short_factors(slots):
    facts = list(map(factor, slots))
    total_powers = {}
    for exponents in facts:
        for p, power in exponents.items():
            total_powers[p] = total_powers.get(p, 0) + power
    short = [prod(p ** v for p, v in exponents.items() if total_powers[p] >= 2)
             for exponents in facts]
    long = [x // h for x, h in zip(slots, short)]
    assert gcd(prod(short), prod(long)) == 1
    assert all(v == 1 for v in factor(prod(long)).values())
    assert prod(short) * prod(long) == prod(slots)
    d, dp, k, kp = slots
    assert all(gcd(x, y) == 1 for x, y in ((d, dp), (k, kp), (d, k), (dp, kp)))
    roots = [prod(p ** (v // 2) for p, v in exponents.items()) for exponents in facts]
    threshold = max(*roots, gcd(d, kp), gcd(dp, k))
    assert prod(short) <= threshold ** 18
    return int(max(gcd(d, kp), gcd(dp, k)) > 1), int(max(roots) > 1)


def check_farey():
    total = removed = nontrivial_gcd = square_factors = 0
    for b in primes_through(157):
        for order in sorted({1, isqrt(b), max(1, isqrt(b) // 2), min(2 * isqrt(b), b - 1)}):
            fractions = sorted({Fraction(a, d) for d in range(1, order + 1)
                                for a in range(d + 1)})
            forward = {}
            for u in range(1, b):
                pos = bisect_right(fractions, Fraction(u, b))
                left, right = fractions[pos - 1], fractions[pos]
                a, d, ap, dp = left.numerator, left.denominator, right.numerator, right.denominator
                k, kp = d * u - b * a, b * ap - dp * u
                slots = d, dp, k, kp
                assert k > 0 and kp > 0 and dp * k + d * kp == b
                assert ap * k + a * kp == u
                assert a * dp % d == (-1) % d and ap * d - a * dp == 1
                assert Fraction(u, b) == left + Fraction(k, b * d)
                for margin in (2, 3, 7):
                    if min(d * k, dp * kp) * margin < b:
                        assert min(j * min((j * u) % b, (-j * u) % b)
                                   for j in range(1, b)) * margin < b
                        removed += 1
                    else:
                        assert min(d, dp) * (margin + 1) > order
                        assert min(k, kp) * margin * order >= b
                        assert max(k, kp) * order < (margin + 1) * b
                gcd_hit, square_hit = check_short_factors(slots)
                nontrivial_gcd += gcd_hit
                square_factors += square_hit
                forward[u] = slots
                total += 1
            reverse = {}
            for d in range(1, order + 1):
                for dp in range(order - d + 1, order + 1):
                    if gcd(d, dp) != 1:
                        continue
                    a = (-pow(dp, -1, d)) % d if d > 1 else 0
                    ap = (1 + dp * a) // d
                    for k in range(1, (b - 1) // dp + 1):
                        kp, rem = divmod(b - dp * k, d)
                        if rem or kp == 0:
                            continue
                        u = ap * k + a * kp
                        assert u not in reverse
                        reverse[u] = d, dp, k, kp
            assert forward == reverse
    return total, removed, nontrivial_gcd, square_factors


def check_shifts():
    primes = [11, 13, 17, 19]
    # Independent rational coefficients keep the finite comparison exact.
    weights = {b: Fraction(b - 1, b * b) for b in primes}
    grams = parsevals = 0
    for j in range(-80, 81):
        total = sum(weights[b] ** 2 * ramanujan(b, j) for b in primes)
        closed = sum(b * weights[b] ** 2 for b in primes if j % b == 0) - sum(
            value ** 2 for value in weights.values())
        assert total == closed
        grams += 1
    for b in primes:
        for length in range(1, b):
            for start in (-b - 2, 0, b - 3):
                window = range(start, start + length)
                score = sum(ramanujan(b, j - k) for j in window for k in window)
                assert Fraction(score, length ** 2) == Fraction(b, length) - 1
                parsevals += 1
    return grams, parsevals


def check_progression_window():
    count = endpoints = 0
    for doubled_y in range(4, 115):
        y = Fraction(doubled_y, 2)
        for d in range(1, 5):
            for dp in range(1, 5):
                if gcd(d, dp) != 1:
                    continue
                for k in range(1, 16):
                    kp = (y - dp * k) / d
                    for margin in (2, 5):
                        original = (max(d, dp) ** 3 <= y < (d + dp) ** 3
                                    and kp > 0 and min(d * k, dp * kp) * margin >= y)
                        real_interval = (max(d, dp) ** 3 <= y < (d + dp) ** 3 and y > dp * k
                                         and y <= margin * d * k
                                         and (margin * dp - d) * y >= margin * dp ** 2 * k)
                        assert original == real_interval
                        if y.denominator == 1:
                            assert (kp.denominator == 1) == ((int(y) - dp * k) % d == 0)
                        if y in (max(d, dp) ** 3, (d + dp) ** 3, dp * k, margin * d * k):
                            endpoints += 1
                        count += 1
    return count, endpoints


def check_fourier_signs():
    # A translated Gaussian has an explicitly complex Fourier transform.
    center, width = 0.36, 0.19

    def window(x):
        return exp(-pi * ((x - center) / width) ** 2)

    def transform(v):
        return width * exp(-pi * (width * v) ** 2) * cexp(-2j * pi * center * v)

    poisson_error = 0.0
    for y in (4.25, 7.8, 11.125):
        for m in (13, 26, 41):
            left = sum(window(u / y) * cexp(-2j * pi * m * u / y) for u in range(-100, 101))
            right = y * sum(transform(m - j * y) for j in range(-60, 61))
            poisson_error = max(poisson_error, abs(left - right))
    assert poisson_error < 1e-11

    # In (4) the factor (1-v/m)^(rho-1) samples V at positive gamma/(2*pi*m).
    max_mellin_error = 0.0
    step = 0.02
    for m in (8192, 16384):
        for point in (0.22, center, 0.51):
            gamma = 2 * pi * m * point
            estimate = sum(transform(q * step)
                           * cexp(complex(-0.5, -gamma) * log1p(-q * step / m))
                           for q in range(-1600, 1601)) * step
            max_mellin_error = max(max_mellin_error, abs(estimate - window(point)))
    assert max_mellin_error < 0.01
    return poisson_error, max_mellin_error


if __name__ == "__main__":
    crt_pairs, weighted = check_crt()
    total, removed, crossed, squares = check_farey()
    grams, parsevals = check_shifts()
    windows, edges = check_progression_window()
    poisson_error, mellin_error = check_fourier_signs()
    print(f"CRT numerator pairs: {crt_pairs}; weighted cutoff checks: {weighted}")
    print(f"Farey forward/inverse rows: {total}; margin deletions: {removed}")
    print(f"Rows with a nontrivial cross-gcd: {crossed}; with a nontrivial square: {squares}")
    print(f"Translation Gram checks: {grams}; finite Parseval checks: {parsevals}")
    print(f"Progression interval checks: {windows}; endpoint checks among them: {edges}")
    print(f"Poisson sign error: {poisson_error:.3g}; finite-m Mellin approximation error: {mellin_error:.3g}")
