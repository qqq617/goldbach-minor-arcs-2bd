"""Finite checks for the displacement sieves, marked partners and shifted tests."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, prod

from check_172_175 import factor
from check_192_195 import field
from check_200_203 import phase_table
from check_224_227 import right_parents


def check_linear_forms():
    counts = Counter()
    for target, a, p, j, r in product((420, 726, 1430, 1610), (31, 37), (43, 47),
                                     range(-24, 25), (7, 11, 13, 17, 19, 23)):
        if j == 0 or target == abs(a * j):
            continue
        b = target * pow(a, -1, r) % r
        for use_partner in (False, True):
            roots = {0, b, (b - j) % r}
            if use_partner:
                roots.add(-j % r)
            observed = set()
            for big in range(r):
                v = p * big
                forms = big * (target - a * v) * (target - a * (v + j))
                if use_partner:
                    forms *= v + j
                if forms % r == 0:
                    observed.add(v % r)
            assert observed == roots
            dimension = 3 + int(use_partner)
            factors = j * (target - a * j) * (target + a * j)
            if target * factors % r:
                assert len(roots) == dimension
            model = (1 - Fraction(1, r)) ** dimension
            if target % r == 0:
                model *= Fraction(r, r - 1) ** 2
            if factors % r == 0:
                model *= 1 + Fraction(10, r)
            assert 1 - Fraction(len(roots), r) <= model
            counts["four_or_three"] += 1
            counts["collisions"] += len(roots) < dimension
        actual = {p * big % r for big in range(r)
                  if big * (p * big - j) * (target + a * j - a * p * big) % r == 0}
        assert actual == {0, j % r, (b + j) % r}
        counts["translated"] += 1
    return counts


def check_shifted_fourier_test():
    period = 48
    modulus, generator = field(period)
    phase = phase_table(period, modulus, generator)
    hits = {j for j in range(1, period) if len(factor(j)) == 2 and
            sum(factor(j).values()) == 2 and min(factor(j)) > 2}
    edges = ((3, 7, 5), (7, 11, 4), (13, 17, 9), (19, 23, 2), (15, 21, 6))

    def correlation(s):
        return sum(w * (int((v + s) % period in hits) - int((u + s) % period in hits))
                   for v, u, w in edges)

    transform = []
    for k in range(period):
        left = sum(phase[k * h % period] for h in hits)
        flow = sum(w * (phase[-k * v % period] - phase[-k * u % period])
                   for v, u, w in edges)
        transform.append(left * flow % modulus)
    for s in range(period):
        value = sum(t * phase[-k * s % period] for k, t in enumerate(transform))
        assert value % modulus == period * correlation(s) % modulus
    tested = 0
    for width, q, theta in product((1, 2, 3, 5), (1, 2, 3, 5), (0, 1, 7)):
        projected = 0
        for k, t in enumerate(transform):
            forward = sum(phase[j * (q * k - theta) % period] for j in range(width))
            backward = sum(phase[-j * (q * k - theta) % period] for j in range(width))
            projected += t * forward * backward
        expanded = sum((width - abs(j)) * phase[-j * theta % period] * correlation(-q * j)
                       for j in range(1 - width, width))
        assert projected % modulus == period * expanded % modulus
        tested += 1
    return period, tested


def check_band_sandwich():
    bands = ((3, 5, 7, 11), (13, 17, 19, 23), (29, 31))
    cutoffs = (2, 2, 4)
    model_checks = point_checks = 0
    for target in (2, 2 * 5, 2 * 3 * 19, 2 * 7 * 13):
        means = [Fraction(0)] * 3
        primes = sum(bands, ())
        for mask in range(1 << len(primes)):
            chosen = {p for i, p in enumerate(primes) if (mask >> i) & 1}
            probability = Fraction(1)
            for p in primes:
                g = Fraction(int(target % p != 0), p - 1)
                probability *= g if p in chosen else 1 - g
            upper = []
            omitted = []
            for band, k in zip(bands, cutoffs):
                count = len(chosen.intersection(band))
                upper.append(sum((-1)**j * comb(count, j) for j in range(k + 1)))
                omitted.append(comb(count, k + 1))
            top = prod(upper)
            low = top - sum(b * prod(upper[:i] + upper[i + 1:]) for i, b in enumerate(omitted))
            exact = int(not chosen)
            assert low <= exact <= top
            for i, value in enumerate((low, exact, top)):
                means[i] += probability * value
            point_checks += 1
        assert means[0] <= means[1] <= means[2]
        assert means[1] == prod(1 - Fraction(int(target % p != 0), p - 1) for p in primes)
        model_checks += 1
    return point_checks, model_checks


def check_real_marked_partners():
    parents = right_parents()
    stats = Counter()
    for target in range(8800000, 8820000, 26):
        for a in (37, 41, 43):
            if target % a == 0:
                continue
            high = {sign: {} for sign in (-1, 1)}
            receivers = {sign: {} for sign in (-1, 1)}
            for m, weight in parents.items():
                if not (target <= 3 * m <= 2 * target and (target - m) % a == 0
                        and gcd(m, target) == 1):
                    continue
                v = (target - m) // a
                primes = factor(v)
                sign = 1 if weight > 0 else -1
                if min(primes) > 67:
                    hit = len(primes) == sum(primes.values()) == 2
                    high[sign][m] = (abs(weight), hit)
                    continue
                r = next((f for f in (3, 5, 7) if f in primes), None)
                s = next((f for f in (11, 13, 17, 19, 23, 29, 31) if f in primes), None)
                if r and s and max(primes.values()) == 1 and min(primes) > 2:
                    receivers[sign][m] = (abs(weight), r, s)
            totals = {sign: sum(values[0] for values in receivers[sign].values()) for sign in (-1, 1)}
            if not all(high[s] and sum(w for w, _ in high[s].values()) <= totals[-s] for s in (-1, 1)):
                continue
            stats["cells"] += 1
            both_signs = set()
            for sign in (-1, 1):
                received = Counter()
                before = after = Fraction(0)
                for x, (supply, hit) in high[sign].items():
                    v = (target - x) // a
                    before += supply * hit
                    outgoing = Fraction(0)
                    for other, (capacity, r, s) in receivers[-sign].items():
                        mass = supply * capacity / totals[-sign]
                        other_v = (target - other) // a
                        j = other_v - v
                        assert j and j % 2 == 0 and a * j == x - other
                        assert (v + j) % (r * s) == 0 and gcd(r * s, j) == 1
                        outgoing += mass
                        received[other] += mass
                        after += mass * hit
                        stats["pairs"] += 1
                        if hit:
                            both_signs.add(sign)
                            stats["hit_pairs"] += 1
                    assert outgoing == supply
                assert before == after
                assert all(total <= receivers[-sign][m][0] for m, total in received.items())
            stats["both_signs"] += len(both_signs) == 2
    assert stats["both_signs"] > 0
    return stats


def check_displacement_sieve():
    checks = 0
    for primes, width in product(((3, 7, 11, 13), (5, 7, 17, 19, 23)), (60, 137, 420)):
        for depth in (2, 4):
            counted = sum(Fraction(1, 2 ** sum(n % p == 0 for p in primes))
                          for n in range(1, width + 1))
            bound = sum((-Fraction(1, 2))**k * (width // prod(subset))
                        for k in range(depth + 1) for subset in combinations(primes, k))
            assert counted <= bound
            checks += 1
    return checks


def check_five_root_sets():
    counts = Counter()
    for target, a, j in product((9800030, 9900014), (31, 37), (-12, -6, -2, 2, 6, 12)):
        first_four = (0, -a * j, target, target - a * j)
        for h in range(-3, 4):
            # In the coordinate a*v, the scaled roots are ordinary integers.
            probes = [("left", 1, -a * h * j), ("right", 1, target - a * h * j)]
            probes.extend(("factor", t, -a * t * h * j) for t in (43, 47))
            for probe, t, fifth_root in probes:
                roots = first_four + (fifth_root,)
                repeated = h == 0 or (probe != "factor" and h == 1)
                assert len(set(roots)) == (4 if repeated else 5)
                discriminant = prod(x - y for x, y in combinations(roots, 2))
                for r in (7, 11, 13, 17, 19, 23):
                    observed = set()
                    for q in range(r):
                        v = t * q
                        if probe == "left":
                            extra = v + h * j
                        elif probe == "right":
                            extra = target - a * (v + h * j)
                        else:
                            extra = q + h * j
                        if q * (v + j) * (target - a * v) * (target - a * (v + j)) * extra % r == 0:
                            observed.add(a * v % r)
                    assert observed == {x % r for x in roots}
                    assert (len(observed) < 5) == (discriminant % r == 0)
                    counts[probe] += 1
                    counts["extra_collision"] += not repeated and len(observed) < 5
                    counts["five_distinct"] += len(observed) == 5
    assert counts["extra_collision"] and counts["five_distinct"]
    return counts


def check_return_to_hit():
    # Finite configurations with both prime factors unshifted and three at the partner.
    # Right signs are evaluated on the actual integers. Rational weights test linearity.
    target = prod((2, 3, 5, 7, 11, 13, 17, 19))
    rows = ((233, 431, -14), (251, 547, 2), (283, 311, 8), (283, 433, 4), (293, 421, -4))
    width = 2
    shifts = range(-width, width + 1)
    signs = Counter()
    signed_hit = Fraction(0)
    differences = Counter()
    for p, big, j in rows:
        v = p * big
        assert factor(v) == {p: 1, big: 1}
        receiver = factor(v + j)
        assert len(receiver) >= 3 and max(receiver.values()) == 1
        for k in (-2, -1, 1, 2):
            for prime in (p, big):
                divisor = gcd(prime + k * j, target)
                assert divisor > 1 and gcd(divisor, j) == 1
        for a in (23, 29, 31, 37, 41, 43, 47, 53):
            if not all(target <= 3 * a * (v + k * j) <= 2 * target for k in (0, 1)):
                continue
            right = [target - a * (v + k * j) for k in (0, 1)]
            sign, partner_sign = [(-1) ** sum(factor(m).values()) for m in right]
            if sign == partner_sign:
                continue
            hits = {}
            for k in shifts:
                left = v + k * j
                for n in (left, target - a * left):
                    divisor = gcd(n, target)
                    assert (divisor == 1) == (k in (0, 1)) and gcd(divisor, j) == 1
                factors = factor(left)
                hits[k] = int(len(factors) == 2 and sum(factors.values()) == 2 and min(factors) > 19)
            assert [k for k in shifts if hits[k]] == [0]
            weight = Fraction(a, p + big)
            signs[sign] += 1
            signed_hit += sign * weight
            for k in range(-width, width):
                differences[k] += sign * weight * (hits[k] - hits[k + 1])
    assert signs[-1] and signs[1] and signed_hit
    assert differences[-1] == -signed_hit and differences[0] == signed_hit
    assert all(differences[k] == 0 for k in (-2, 1))
    projected = sum(Fraction(width - abs(k), width) * differences[k]
                    for k in range(1 - width, width))
    assert projected == signed_hit / width
    return signs


if __name__ == "__main__":
    print("Local root sets and collisions:", dict(check_linear_forms()))
    print("Fourier coefficients and Fejer projections:", *check_shifted_fourier_test())
    print("Bandwise sieve inequalities and exact local densities:", *check_band_sandwich())
    print("Marked transport on finite prime rows:", dict(check_real_marked_partners()))
    print("Displacement sieve inequalities:", check_displacement_sieve())
    print("Five-form root sets along the actual displacement:", dict(check_five_root_sets()))
    print("Single-hit progressions with a nonzero signed difference:", dict(check_return_to_hit()))
