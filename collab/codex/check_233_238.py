"""Finite checks of shared prime labels and Fourier tests on the actual pairs."""

from cmath import exp
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, pi, prod

from check_172_175 import factor, mobius, primes_through, ramanujan
from check_192_195 import field
from check_200_203 import phase_table


def is_hit(n, cutoff):
    if n <= 1:
        return False
    factors = factor(n)
    return len(factors) == sum(factors.values()) == 2 and min(factors) > cutoff


def check_receiver_denominators():
    values = {v: 1 + v % 5 for v in range(51, 308) if is_hit(v, 5)}
    mass = sum(values.values())
    receivers = ((315, 15, 2), (441, 21, 1), (525, 105, 3), (735, 35, 4))
    total = sum(w for _, _, w in receivers)
    loads = Counter()
    variance = difference = variation = 0
    for v_prime, q, weight in receivers:
        assert v_prime % q == 0
        weights = Counter()
        for v, f in values.items():
            weights[(v_prime - v) % q] += f
        centered = [weights[c] - Fraction(mass, q) for c in range(q)]
        probe = [Fraction((v_prime // q + c * c) % 9 - 4, 4) for c in range(q)]
        difference += weight * sum(x * y for x, y in zip(centered, probe))
        variation += weight * sum(abs(x) for x in centered)
        variance += weight * q * sum(x * x for x in centered)
        for g in range(2, q + 1):
            if q % g == 0:
                loads[g] += weight
    assert abs(difference) <= variation and variation**2 <= total * variance
    regrouped = 0
    for g, weight in loads.items():
        residues = Counter()
        for v, f in values.items():
            residues[v % g] += f
        kernels = [ramanujan(g, i) for i in range(g)]
        primitive_energy = sum(x * y * kernels[(c - d) % g]
                               for c, x in residues.items() for d, y in residues.items())
        assert primitive_energy >= 0
        regrouped += weight * primitive_energy
    assert regrouped == variance
    return len(values), len(loads)


def check_real_transport():
    target, a = 19234546, 13
    labels = (5 * 7 * 19, 5 * 11 * 19)
    harmonic = {q: Fraction(1, prod(r - 1 for r in factor(q))) for q in labels}
    beta = {q: val / sum(harmonic.values()) for q, val in harmonic.items()}
    primes = primes_through(199)
    sources = defaultdict(dict)
    capacities = defaultdict(dict)
    source_mass = Counter()
    unit_records = 0
    for b, e, (small, large) in product((p for p in primes if p > 97),
                                        (17, 19, 23, 29, 31, 21, 33),
                                        combinations((p for p in primes if 35 < p <= 97), 2)):
        x = b * e * small * large
        if not target <= 3 * x <= 2 * target or (target - x) % a or gcd(x, target) != 1:
            continue
        v = (target - x) // a
        factors = factor(v)
        sign = 1 if e not in (21, 33) else -1
        assert sign == (-1) ** sum(factor(x).values())
        if min(factors) > 31:
            # Common rescaling makes the toy sources fit the available true receiver rows.
            supply = Fraction(b, 10**7)
            sources[sign][v] = supply
            if is_hit(v, 31):
                source_mass[sign] += supply
                p, big = sorted(factors)
                for q in labels:
                    if gcd(a * e * small * large * b * v, q) == 1:
                        assert v * pow(p, -1, q) % q == big % q
                        assert (target - a * v) * pow(e * small * b, -1, q) % q == large % q
                        unit_records += 1
        if len(factors) < 4 or max(factors.values()) > 1:
            continue
        for q in labels:
            if v % q == 0:
                capacities[sign, q][v] = Fraction(b, 16**3)
    shared = set(capacities[1, labels[0]]) & set(capacities[1, labels[1]])
    assert shared and unit_records and all(source_mass.values())
    received = Counter()
    kept = Counter()
    removed = Counter()
    edges = hit_edges = 0
    for sign, q in product((-1, 1), labels):
        receivers = capacities[-sign, q]
        capacity = sum(receivers.values())
        assert sum(sources[sign].values()) * beta[q] <= capacity
        for v, supply in sources[sign].items():
            row = Fraction(0)
            for v_prime, available in receivers.items():
                w = supply * beta[q] * available / capacity
                j = v_prime - v
                assert j != 0 and j % q == -v % q and not is_hit(v_prime, 31)
                received[-sign, q, v_prime] += w
                row += w
                edges += 1
                if is_hit(v, 31):
                    hit_edges += 1
                    assert gcd(q, j) == 1
                    if any(is_hit(v + h * j, 31) for h in (-2, -1, 2)):
                        removed[sign, q] += w
                    else:
                        kept[sign, q] += w
            assert row == supply * beta[q]
        assert kept[sign, q] + removed[sign, q] == beta[q] * source_mass[sign]
    assert all(w <= capacities[sign, q][v] for (sign, q, v), w in received.items())
    assert sum(kept.values()) > 0 and sum(removed.values()) > 0
    return edges, hit_edges, unit_records


def check_residue_records():
    target = 422
    records = 0
    for r in (3, 5, 7):
        left, right = set(), set()
        units = range(1, r)
        for a, e, small, split, other in product(units, repeat=5):
            v = split * other % r
            if (target - a * v) % r:
                left.add((a, e, small, v, split))
            v = (target - e * small * split * other) * pow(a, -1, r) % r
            if v:
                right.add((a, e, small, v, split))
        assert left == right and len(left) == (r - 1)**4 * (r - 2)
        records += len(left)
    return records


def check_short_frequency_box():
    divisors, widths, centers = (5, 7, 11), (2, 2, 3), (2, 3, 5)
    q = prod(divisors)
    modulus, generator = field(q)
    phase = phase_table(q, modulus, generator)
    kernel = []
    absolute_sum = 0.0
    for u in range(q):
        value = 1
        envelope = 1.0
        for d, width, center in zip(divisors, widths, centers):
            stride = q // d
            forward = sum(phase[stride * k * u % q] for k in range(width))
            backward = sum(phase[-stride * k * u % q] for k in range(width))
            value *= phase[stride * center * u % q] * forward * backward * pow(width**2, -1, modulus)
            envelope *= abs(sum(exp(2j * pi * k * u / d) for k in range(width)) / width)**2
        kernel.append(value % modulus)
        absolute_sum += envelope
        assert sum(phase[c * u % q] for c in range(q)) % modulus == (q if u == 0 else 0)
    assert kernel[0] == 1 and abs(absolute_sum - q / prod(widths)) < 1e-9
    multipliers = {}
    for offsets in product(*(range(1 - width, width) for width in widths)):
        h = sum((q // d) * (center + k) for d, center, k in zip(divisors, centers, offsets)) % q
        assert h not in multipliers and gcd(h, q) == 1
        multipliers[h] = prod(d * (width - abs(k)) * pow(width**2, -1, modulus)
                              for d, width, k in zip(divisors, widths, offsets)) % modulus
    for h in range(q):
        transformed = sum(value * phase[-h * u % q] for u, value in enumerate(kernel))
        assert transformed % modulus == multipliers.get(h, 0)
    block = 17 * q
    hits = [i for i in range(q) if is_hit(block + i, 7)]
    coefficients = {h: sum(phase[-h * i % q] for i in hits) for h in multipliers}
    for v in range(q):
        physical = sum(kernel[(v - i) % q] for i in hits)
        spectral = sum(w * coefficients[h] * phase[h * v % q] for h, w in multipliers.items())
        assert q * physical % modulus == spectral % modulus
    return len(multipliers), q


def centered(h, q):
    return (h + q // 2) % q - q // 2


def check_anchored_progressions():
    primes = (5, 7, 11)
    q = prod(primes)
    modulus, generator = field(q)
    phase = phase_table(q, modulus, generator)
    anchors = [(q // p) * pow(q // p, -1, p) % q for p in primes]
    changed = points = 0
    for v, j, other_prime in ((15781, 4, 41), (23479, 6, 61), (28103, 2, 73)):
        assert v + j == q * other_prime and is_hit(v, 31)
        hits = {h for h in range(q) if is_hit(v + centered(h, q) * j, 31)}
        assert len(hits) > 1 and all(h % q not in hits for h in (-3, -2, -1, 1, 2, 3))
        assert all(gcd(h - 1, q) == 1 for h in hits)
        spectrum = {k: sum(phase[-k * h % q] for h in hits) % modulus
                    for k in range(q) if gcd(k, q) == 1}
        for h in range(q):
            for size in range(1, len(primes) + 1):
                for subset in combinations(anchors, size):
                    assert (h + (1 - h) * sum(subset)) % q not in hits
                    changed += 1
            recovered = sum(value * phase[k * h % q] * prod(
                1 - phase[k * (1 - h) * u % q] for u in anchors)
                for k, value in spectrum.items())
            assert recovered % modulus == q * int(h in hits) % modulus
            points += 1
    return changed, points


def check_whole_quotient():
    target, a = 30014, 17
    good = exceptions = projections = 0
    for v, j in ((589, 6), (629, -14), (1159, -4)):
        q = v + j
        primes = tuple(factor(q))
        assert prod(primes) == q and len(primes) >= 3 and gcd(a * v * q, target) == 1
        hits = {h for h in range(q) if target <= 3 * a * (v + centered(h, q) * j) <= 2 * target
                and is_hit(v + centered(h, q) * j, 11)}
        assert 0 in hits and all(h % q not in hits for h in (-2, -1, 1, 2))
        bad = False
        for h in range(-2, 3):
            for t in primes:
                d = q // t
                u = d * pow(d, -1, t)
                at = centered(h + (1 - h) * u, q)
                if at % q in hits:
                    assert t > 11 and 3 * a * 11 * t <= 2 * target
                    k = (at - h) // d
                    assert (at - h) % d == 0 and k != 0 and (k * d + h - 1) % t == 0
                    assert abs(k) <= Fraction(q, abs(j) * d) + Fraction(2, d)
                    bad = True
            for t, s in combinations(primes, 2):
                assert all(not (idx % t == idx % s == 1) for idx in hits)
        good += not bad
        exceptions += bad
        modulus, generator = field(q)
        phase = phase_table(q, modulus, generator)
        spectrum = {k: sum(phase[-k * h % q] for h in hits) % modulus
                    for k in range(q) if gcd(k, q) == 1}
        anchors = [(q // t) * pow(q // t, -1, t) % q for t in primes]
        mismatches = []
        for h in range(-2, 3):
            anchored = sum(f * phase[k * h % q] * prod(
                1 - phase[k * (1 - h) * u % q] for u in anchors)
                for k, f in spectrum.items())
            if anchored % modulus != q * int(h % q in hits) % modulus:
                mismatches.append(h)
        assert bool(mismatches) == bad
        divisors = [d for d in range(1, q + 1) if q % d == 0]
        counts = {d: Counter(h % (q // d) for h in hits) for d in divisors}
        projected = []
        for h in range(q):
            value = sum(Fraction(mobius(d) * counts[d][h % (q // d)], d) for d in divisors)
            reduced = value.numerator * pow(value.denominator, -1, modulus) % modulus
            actual = sum(f * phase[k * h % q] for k, f in spectrum.items())
            assert q * reduced % modulus == actual % modulus
            projected.append(reduced)
            projections += 1
        # A twice-squared normalized geometric sum, with an arbitrary band center.
        width, center = 13, q // 3
        triangle = {k: width - abs(k) for k in range(1 - width, width)}
        band = Counter()
        for k, n in triangle.items():
            for l, m in triangle.items():
                band[(center + k + l) % q] += n * m
        physical = 0
        for h in range(q):
            forward = sum(phase[k * h % q] for k in range(width))
            backward = sum(phase[-k * h % q] for k in range(width))
            physical += phase[center * h % q] * (forward * backward)**2 * projected[-h % q]
        spectral = sum(n * spectrum.get(k, 0) for k, n in band.items())
        assert physical % modulus == spectral % modulus and sum(band.values()) == width**4
    assert good == 2 and exceptions == 1
    return good, exceptions, projections


if __name__ == "__main__":
    print("Source rows and reduced denominators:", *check_receiver_denominators())
    print("Real labeled edges, hit edges and unit records:", *check_real_transport())
    print("Identical left and right residue records:", check_residue_records())
    print("Primitive frequencies and verified block positions:", *check_short_frequency_box())
    print("Forced CRT zeros and reconstructed progression entries:", *check_anchored_progressions())
    print("Whole quotients, inverse-window exceptions and projection checks:", *check_whole_quotient())
