"""Finite arithmetic checks for the marker harmonics, matching, and sieve swap."""

from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, fsum, gcd, isclose, log, prod

from check_172_175 import factor, primes_through
from check_192_195 import field
from check_200_203 import phase_table


@cache
def roots(order):
    modulus, generator = field(order)
    return modulus, phase_table(order, modulus, generator)


def check_cross_phases():
    target, a = 19234546, 13
    primes = primes_through(199)
    hits, misses = defaultdict(list), defaultdict(list)
    for b, e, (h, u) in product((p for p in primes if p > 97),
                                (17, 19, 23, 29, 31, 21, 33),
                                combinations((p for p in primes if 35 < p <= 97), 2)):
        x = b * e * h * u
        if not target <= 3 * x <= 2 * target or (target-x) % a or gcd(target, x) != 1:
            continue
        factors = factor((target-x) // a)
        sign = -1 if e in (21, 33) else 1
        if len(factors) == sum(factors.values()) == 2 and min(factors) > 31:
            hits[sign].append((x, e))
        if len(factors) >= 3 and max(factors.values()) == 1:
            misses[sign].append((x, e))

    edges = slopes = 0
    for sign in (-1, 1):
        assert hits[sign] and misses[-sign]
        for source, receiver in product(hits[sign][:20], misses[-sign][:20]):
            (xp, p0), (xm, f) = (source, receiver) if sign == 1 else (receiver, source)
            r, s = factor(f)
            assert xp % p0 == xm % f == 0 and gcd(xp, f) == gcd(xm, p0) == 1
            order = p0 * f
            modulus, table = roots(order)
            x, y = source[0], receiver[0]

            def phase(value, d):
                return table[(value % d) * (order // d)]

            cross = (phase(xm, p0), phase(xp, r), phase(xp, s))
            actual = prod(phase(x, d) - phase(y, d) for d in (p0, r, s))
            expanded = sum((-1)**len(subset) * prod(subset)
                           for count in range(4) for subset in combinations(cross, count))
            assert (actual - sign * expanded) % modulus == 0
            assert (phase(x, p0)-phase(y, p0)-sign*(1-cross[0])) % modulus == 0
            assert (phase(y, f)-phase(x, f)-sign*(1-phase(xp, f))) % modulus == 0
            c_f = target * pow(f, -1, a) % a
            assert (xm // f - c_f) % a == 0
            j = (xm // f - c_f) // a
            for k, m, n in ((1, 2, -1), (-2, 0, 1), (0, 1, 1), (0, 0, -1)):
                direct = phase(k*xm, p0) * phase(m*xp, r) * phase(n*xp, s)
                grouped = phase(k*f*c_f, p0) * phase(k*a*f*j, p0) * phase((m*s+n*r)*xp, f)
                assert (direct - grouped) % modulus == 0
                slopes += 1
            edges += 1
    return edges, slopes


def check_sieve_swap():
    target = 2**31
    swaps = overlaps = sieve_terms = 0
    for (ep, em), a, small_mod in product(((443, 451), (467, 473), (461, 451)),
                                           (17, 19), (3*5, 3*5*7, 25*7)):
        modulus = a * small_mod
        for c in range(1, modulus):
            if gcd(c, modulus) != 1:
                continue
            def swap(value):
                return target**2 * pow(ep * em * value, -1, modulus) % modulus

            other = swap(c)
            assert swap(other) == c
            pos, neg = target-ep*c, target-em*c
            new_pos, new_neg = target-ep*other, target-em*other
            assert (new_pos*em*c + target*neg) % modulus == 0
            assert (new_neg*ep*c + target*pos) % modulus == 0
            assert gcd(pos, modulus) == gcd(new_neg, modulus)
            assert gcd(neg, modulus) == gcd(new_pos, modulus)
            small_primes = tuple(factor(small_mod))
            for witness in small_primes:
                pos_bits = tuple(pos % q == 0 or (q < witness and neg % q == 0)
                                 for q in small_primes)
                neg_bits = tuple(new_neg % q == 0 or (q < witness and new_pos % q == 0)
                                 for q in small_primes)
                pos_row = pos % a == 0 and neg % witness == 0
                neg_row = new_neg % a == 0 and new_pos % witness == 0
                assert pos_row == neg_row and pos_bits == neg_bits
                if not pos_row:
                    continue
                events = sum(pos_bits)
                for k in range(len(small_primes)+1):
                    truncated = sum((-1)**j * comb(events, j) for j in range(k+1))
                    assert abs(truncated - int(events == 0)) <= comb(events, k+1)
                    sieve_terms += 1
            overlaps += int(any(pos % q == neg % q == 0 for q in small_primes))
            swaps += 1
    assert overlaps and sieve_terms
    return swaps, overlaps, sieve_terms


def check_common_cofactor():
    target = 2**31
    markers = {e: 1 for e in (443, 449, 457, 461, 467, 479)}
    markers.update({11*41: -1, 11*43: -1})
    assert all(gcd(e, target) == 1 for e in markers)
    tags = (17, 19, 23, 29, 31, 37)
    primes = primes_through(1103)
    z, y = 5, 7
    cells = defaultdict(lambda: {-1: [], 1: []})
    for e, sign in sorted(markers.items()):
        cells[e // 22][sign].append(e)
    pairs = [pair for cell in cells.values() for pair in zip(cell[1], cell[-1])]
    unused = set(markers).difference(e for pair in pairs for e in pair)
    assert len(unused) == sum(abs(len(cell[1])-len(cell[-1])) for cell in cells.values())
    assert len(pairs) == 2 and all(0 < abs(p-f) < min(tags) for p, f in pairs)

    def central(n):
        return target <= 3*n <= 2*target

    @cache
    def hit(n):
        if central(n):
            for a in tags:
                if n % a:
                    continue
                factors = factor(n // a)
                if len(factors) == sum(factors.values()) == 2:
                    p, big = sorted(factors)
                    if p > 47 and 25*big > 27*p:
                        return a
        return 0

    def least_through(n, bound):
        return next((q for q in (2, 3, 5, 7) if q <= bound and n % q == 0), None)

    raw, unmatched, boundary, matched, removed, log_change = [], [], [], [], [], []
    base = defaultdict(lambda: [0., 0.])
    hit_mass = defaultdict(lambda: [0., 0.])
    seen = [0, 0]
    for b, (h, u) in product((p for p in primes if p > 485),
                             combinations((p for p in primes if 47 <= p <= 103), 2)):
        t = h * u
        share = ((log(u) if 47 < h <= 83 else 0) + (log(h) if 47 < u <= 83 else 0))/log(t)
        if not share:
            continue
        c = b * t
        right = log(b) * share
        individual = {}
        for e, sign in markers.items():
            n = target - c*e
            a = hit(n)
            individual[e] = sign*right*log(n/a) if a else 0
        raw.extend(individual.values())
        unmatched.extend(individual[e] for e in unused)
        for ep, em in pairs:
            endpoints = (target-c*ep, target-c*em)
            subtotal = individual[ep] + individual[em]
            if not all(central(n) for n in endpoints):
                boundary.append(subtotal)
                continue
            matched.append(subtotal)
            for side, sign in enumerate((1, -1)):
                n, opposite = endpoints[side], endpoints[1-side]
                left = hit(n)
                if left:
                    assert gcd(n, opposite) == 1
                witness = least_through(opposite, z)
                if witness is None:
                    if left:
                        removed.append(sign*right*log(n/left))
                    continue
                for a in tags:
                    if n % a or least_through(n//a, y) is not None:
                        continue
                    key = ep, em, a, t, witness
                    weight = right * log(sum(endpoints)/(2*a))
                    base[key][side] += weight
                    if left == a:
                        hit_mass[key][side] += weight
                        log_change.append(sign*(right*log(n/a)-weight))
                        seen[side] += 1
    assert all(seen) and any(p and m for p, m in base.values())
    assert isclose(fsum(raw), fsum(unmatched+boundary+matched), abs_tol=1e-8)
    frozen, reduced, correction, variation = [], [], [], []
    for key, (rp, rm) in base.items():
        hp, hm = hit_mass[key]
        assert 0 <= hp <= rp and 0 <= hm <= rm
        hp_rate, hm_rate = hp/rp if rp else 0, hm/rm if rm else 0
        common = min(rp, rm)
        rem = (rp-common)*hp_rate - (rm-common)*hm_rate
        assert abs(rem) <= abs(rp-rm) + 1e-10
        reduced.append(common*(hp_rate-hm_rate))
        correction.append(rem)
        frozen.append(hp-hm)
        variation.append(abs(rp-rm))
    assert isclose(fsum(matched), fsum(removed+log_change+frozen), abs_tol=1e-8)
    assert isclose(fsum(frozen), fsum(reduced+correction), abs_tol=1e-8)
    assert fsum(variation) > 0
    return len(base), sum(bool(p and m) for p, m in base.values()), *seen


def check_distinct_hit_example():
    target, ep, em, a, t = 2**31, 443, 11*41, 17, 53*73
    modulus = a*3*5*7
    c, other = 601*t, 743*t
    assert all(factor(b) == {b: 1} for b in (601, 743))
    assert c % modulus == 1199 and other % modulus == 817
    assert target**2 * pow(ep*em*c, -1, modulus) % modulus == other % modulus
    four = [target-e*x for e, x in product((ep, em), (c, other))]
    assert all(target <= 3*n <= 2*target for n in four)
    pos, other_pos, neg, other_neg = four
    assert min(factor(neg)) == min(factor(other_pos)) == 3
    assert pos % a == other_neg % a == 0
    assert factor(pos//a) == {13: 1, 431: 1, 11731: 1}
    assert factor(other_neg//a) == {293: 1, 170851: 1}
    return pos//a, other_neg//a


if __name__ == "__main__":
    print("Directed hit edges and mixed phase identities:", *check_cross_phases())
    print("Unit swaps, coincident roots and sieve truncations:", *check_sieve_swap())
    print("Candidate groups, groups with both signs, and hits by sign:", *check_common_cofactor())
    print("Actual opposite quotients after the same local swap:", *check_distinct_hit_example())
