"""Exact algebra checks for the reflected shifts, local signs and single-modulus formula."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod

from check_172_175 import factor, ramanujan
from check_176_178 import phi
from check_179_181 import divisors
from check_192_195 import characters, field, units


@cache
def phase_table(q, modulus, generator):
    root = pow(generator, (modulus - 1) // q, modulus)
    return tuple(pow(root, j, modulus) for j in range(q))


def prime_power_reflections(q, a):
    """CRT units that change sign at exactly one odd prime power coprime to a."""
    reflections = {}
    for p, exponent in factor(q).items():
        if (2 * a) % p:
            power = p**exponent
            other = q // power
            reflections[p] = (1 - 2 * other * pow(other, -1, power)) % q
    return reflections


def check_divisor_bound():
    checks = weights = 0
    size = 41
    harmonic = sum(Fraction(1, j) for j in range(1, 2 * size))
    for order in (1, 2, 3, 4):
        roots = {q: [t for t in units(q) if pow(t, order, q) == 1 % q]
                 for q in range(1, 2 * size)}
        for a in (42, 54, 76):
            for b in range(28, 111, 3):
                if b == a:
                    continue
                difference = abs(b**order - a**order)
                actual = Fraction(0)
                for q, candidates in roots.items():
                    maximum = 0
                    for t in candidates:
                        common = gcd(q, b - a * t)
                        assert difference % common == 0
                        maximum = max(maximum, sum(divisors(common)))
                        checks += 1
                    actual += Fraction(maximum, q * size)
                assert actual <= harmonic * len(divisors(difference)) / size
                weights += 1
    return checks, weights


def check_translates_and_signs():
    translates = masses = sectors = 0
    left = {n: (n % 7) - 3 for n in range(7, 31)}
    right = {n: (n % 5) - 2 for n in range(11, 39)}
    correlation = defaultdict(int)
    for n, f in left.items():
        for m, g in right.items():
            correlation[n + m] += f * g

    for q in (8, 9, 15, 21, 24, 25, 28, 35, 45, 63, 65):
        modulus, gen = field(q)
        group = units(q)
        chars = characters(q, modulus, gen)
        phase = phase_table(q, modulus, gen)
        norm = pow(phi(q), -1, modulus)

        def transform(weights):
            values = {h: sum(v * phase[h * n % q] for n, v in weights.items()) % modulus
                      for h in group}
            return [norm * sum(values[h] * pow(chi[h], -1, modulus) for h in group) % modulus
                    for chi in chars]

        alpha, beta = transform(left), transform(right)
        signatures = {tuple(chi[h] for h in group): i for i, chi in enumerate(chars)}
        for a in (28, 40, 54):
            gauss = [sum(chi[h] * phase[-a * h % q] for h in group) % modulus for chi in chars]
            dual = [sum(pow(chi[h], -1, modulus) * phase[a * h % q] for h in group) % modulus
                    for chi in chars]
            spectrum = [0] * len(chars)
            for i, chi in enumerate(chars):
                for j, eta in enumerate(chars):
                    label = tuple(chi[h] * eta[h] % modulus for h in group)
                    k = signatures[label]
                    spectrum[k] = (spectrum[k] + alpha[i] * beta[j] * gauss[k]) % modulus

            for t in group:
                inv_t = pow(t, -1, q)
                signed = sum(c * chi[t] for c, chi in zip(spectrum, chars))
                shifted = sum(v * ramanujan(q, b - a * inv_t) for b, v in correlation.items())
                assert (signed - shifted) % modulus == 0
                diagonal = sum(chi[t] * g * d for chi, g, d in zip(chars, gauss, dual))
                assert (diagonal * norm - ramanujan(q, a * (1 - inv_t))) % modulus == 0
                translates += 1

            reflections = prime_power_reflections(q, a)
            by_sign, prob = defaultdict(int), defaultdict(int)
            for i, chi in enumerate(chars):
                label = tuple(1 if chi[t] == 1 else -1 for t in reflections.values())
                assert all(chi[t] in (1, modulus - 1) for t in reflections.values())
                by_sign[label] += spectrum[i]
                prob[label] += gauss[i] * dual[i] * norm**2

            total = Fraction(0)
            for label in product((1, -1), repeat=len(reflections)):
                exact_mass = Fraction(1)
                for sign, p in zip(label, reflections):
                    kappa = Fraction(-1, p - 1) if q % (p * p) else 0
                    exact_mass *= (1 + sign * Fraction(kappa)) / 2
                assert (prob[label] * exact_mass.denominator - exact_mass.numerator) % modulus == 0
                total += exact_mass
                inverse_sum = 0
                for bits in product((0, 1), repeat=len(reflections)):
                    t = prod(v for v, bit in zip(reflections.values(), bits) if bit) % q
                    sign = prod(e for e, bit in zip(label, bits) if bit)
                    inverse_sum += sign * sum(v * ramanujan(q, b - a * t)
                                              for b, v in correlation.items())
                assert (by_sign[label] * 2**len(reflections) - inverse_sum) % modulus == 0
                sectors += 1
            assert total == 1
            masses += 1
    return translates, masses, sectors


def check_single_modulus():
    roots = excluded = 0
    a = 120
    values = {b: (b % 7) - 3 for b in range(58, 315)}
    values.update({a: 370, 74: -83, 158: 95, 237: -87})
    exceptional = {b for b, v in values.items() if b != a and abs(v) > 3}
    for r in (17, 19, 23, 29, 31, 37, 41, 43):
        if any((b * b - a * a) % r == 0 for b in exceptional):
            excluded += 1
            continue
        for u in (7, 11, 35, 77):
            q = r * u
            for t in units(q):
                if t * t % q != 1:
                    continue
                full = sum(v * ramanujan(q, b - a * t) for b, v in values.items())
                diagonal = values[a] * ramanujan(q, a * (1 - t))
                good = sum(abs(v * ramanujan(q, b - a * t)) for b, v in values.items()
                           if b != a and b not in exceptional)
                bad = sum(abs(values[b]) for b in exceptional) * phi(u)
                assert abs(full - diagonal) <= good + bad
                assert all(abs(ramanujan(r, b - a * t)) == 1 for b in exceptional)
                roots += 1
    assert roots and excluded
    return roots, excluded


def check_jacobi_normalization():
    pairs = zeros = flat_vectors = 0
    for q in (77, 91, 143, 7 * 11 * 13):
        modulus, gen = field(q)
        phase = phase_table(q, modulus, gen)
        primes = tuple(factor(q))
        group = units(q)
        signs = prime_power_reflections(q, 4)
        local_pairs = []
        for p in primes:
            chars = characters(p, modulus, gen)
            nonreal = [chi for chi in chars if any(z not in (1, modulus - 1) for z in chi.values())]
            choices = []
            for chi, eta in product(nonreal, repeat=2):
                if chi[p - 1] * eta[p - 1] % modulus != modulus - 1:
                    continue
                jacobi = sum(pow(chi[x] * eta[(1 - x) % p], -1, modulus) for x in range(2, p))
                choices.append((chi, eta, jacobi % modulus))
            assert choices
            local_pairs.append(choices)

        # The triple modulus is sampled reproducibly across all three local lists.
        stride = max(1, prod(map(len, local_pairs)) // 80)
        w = Fraction(q, 2**len(primes) * phi(q))
        for index, local in enumerate(product(*local_pairs)):
            if index % stride:
                continue
            chi = {h: prod(c[h % p] for p, (c, _, _) in zip(primes, local)) % modulus
                   for h in group}
            eta = {h: prod(e[h % p] for p, (_, e, _) in zip(primes, local)) % modulus
                   for h in group}
            norm = pow(phi(q), -1, modulus)
            for a in (4, 16):
                # Left and right include both unit and nonunit input rows.
                n, m = (primes[0], 2) if index % 5 == 0 else (3, 5)
                left = norm * sum(pow(chi[h], -1, modulus) * phase[h * n % q] for h in group)
                right = norm * sum(pow(eta[h], -1, modulus) * phase[h * m % q] for h in group)
                mixed = sum(chi[h] * eta[h] * phase[-a * h % q] for h in group)
                actual = left * right * mixed * norm
                jacobi = prod(v for _, _, v in local)
                target = (2**len(primes) * norm**2 * chi.get(n, 0) * eta.get(m, 0)
                          * pow(chi[a] * eta[a], -1, modulus) * jacobi)
                assert (w.denominator * actual - w.numerator * target) % modulus == 0
                pairs += 1
                zeros += gcd(n * m, q) != 1

        for a in (4, 16):
            h0 = next(h for h in group if all(
                a * h * pow(q // p, -1, p) % p == (p + 2) // 4 for p in primes))
            average = 0
            for bits in product((0, 1), repeat=len(primes)):
                t = prod(signs[p] for p, bit in zip(primes, bits) if bit) % q
                average += (-1)**sum(bits) * phase[-a * h0 * t % q]
            local_sines = 1
            for p in primes:
                phase_p = phase_table(p, modulus, gen)
                x = a * h0 * pow(q // p, -1, p) % p
                local_sines *= phase_p[-x % p] - phase_p[x]
            assert (average - local_sines) % modulus == 0
            flat_vectors += 1
    assert 0 < zeros < pairs
    return pairs, zeros, flat_vectors


if __name__ == "__main__":
    print("Root and divisor implications, summed bounds:", *check_divisor_bound())
    print("Fourier translates, probability totals, signed sectors:", *check_translates_and_signs())
    print("Good-prime single-modulus bounds, primes excluded:", *check_single_modulus())
    print("Normalized Jacobi terms, nonunit zeros, flat tensor checks:", *check_jacobi_normalization())
