"""Finite checks with genuine prime slots for the joint p,b progression."""

from bisect import bisect_left, bisect_right
from cmath import exp
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import fsum, gcd, isclose, log, pi

from check_172_175 import factor, mobius, primes_through


A = 2**27 + 32
L = log(2*A)
SMALL = primes_through(283)
LEFT_TAGS = (11, 13, 17, 19)
PRIME_P = [p for p in SMALL if 167 <= p <= 239]
PRIME_B = [b for b in SMALL if 173 <= b <= 283]
RIGHT_PAIRS = ((131, 7*19), (157, 7*23))
MARKERS = {131: 1, 137: 1, 157: 1, 163: 1, 133: -1, 161: -1}
LARGE = primes_through(50000)


def central(n):
    return A <= 3*n <= 2*A


def central_interval(divisor):
    return (A + 3*divisor - 1) // (3*divisor), 2*A // (3*divisor)


@cache
def left_column(p):
    left = {}
    for a in LEFT_TAGS:
        low, high = central_interval(p*a)
        low = max(low, (11*p)//10 + 1)
        assert high < 50000
        for big in LARGE[bisect_left(LARGE, low):bisect_right(LARGE, high)]:
            d = a*big
            if gcd(d, A) != 1:
                continue
            assert d not in left
            left[d] = log(p*big)/L
    return left


def right_columns():
    parents, semiprimes = {}, {}
    for h, u in combinations((v for v in SMALL if 29 <= v <= 97), 2):
        if 10*u <= 11*h:
            continue
        weight = ((log(u) if 35 < h <= 83 else 0)
                  + (log(h) if 35 < u <= 83 else 0))/log(h*u)
        if not weight:
            continue
        semiprimes[h*u] = weight
        for e, sign in MARKERS.items():
            g = e*h*u
            assert g not in parents and gcd(g, A) == 1
            parents[g] = sign*weight
    return parents, semiprimes


def progression(p, b):
    low, high = central_interval(b)
    first = low + (A*pow(b, -1, p)-low) % p
    count = (high-first)//p + 1
    return first, (A-b*first)//p, count


def check_rows(parents):
    direct = defaultdict(lambda: [0., 0.])
    hit_counts = [0, 0]
    for b in PRIME_B:
        for g, w in parents.items():
            n = A-b*g
            if not central(n):
                continue
            for a in LEFT_TAGS:
                if n % a:
                    continue
                factors = factor(n//a)
                if len(factors) != 2 or sum(factors.values()) != 2:
                    continue
                p, big = sorted(factors)
                if p not in PRIME_P or 10*big <= 11*p:
                    continue
                side = int(w < 0)
                direct[p, b][side] += log(n//a)*log(b)*abs(w)
                hit_counts[side] += 1
    pairs, positions = 0, 0
    both, single = [], []
    for p, b in product(PRIME_P, PRIME_B):
        if p == b:
            continue
        g0, d0, n = progression(p, b)
        assert abs(n-Fraction(A, 3*p*b)) <= 1
        actual = [0., 0.]
        for k in range(n):
            g, d = g0+p*k, d0-b*k
            assert p*d+b*g == A and central(p*d) and central(b*g)
            value = left_column(p).get(d, 0)*parents.get(g, 0)*log(b)*L
            actual[value < 0] += abs(value)
        assert all(isclose(x, y, abs_tol=1e-9) for x, y in zip(actual, direct[p, b]))
        pairs += 1
        positions += n
        if all(actual):
            both.append((p, b))
        elif any(actual):
            single.append((p, b))
    assert all(hit_counts) and both
    return pairs, positions, hit_counts, both+single


def check_candidate_masses(semiprimes):
    base, hits = defaultdict(lambda: [0., 0.]), defaultdict(lambda: [0., 0.])
    actual = []
    for (ep, em), p, b in product(RIGHT_PAIRS, PRIME_P, PRIME_B):
        if p == b:
            continue
        for t, y_weight in semiprimes.items():
            np, nm = A-ep*b*t, A-em*b*t
            if not central(np) or not central(nm):
                continue
            for side, (n, other) in enumerate(((np, nm), (nm, np))):
                if n % p or gcd(n//p, 30) != 1:
                    continue
                witness = next((q for q in (2, 3, 5) if other % q == 0), None)
                if witness is None:
                    continue
                key = ep, em, p, b, witness, t//1500
                w = L*log(b)*y_weight
                probe = left_column(p).get(n//p, 0)
                base[key][side] += w
                hits[key][side] += w*probe
                actual.append((-1)**side * w*probe)
    paired, correction = [], []
    for key, (bp, bm) in base.items():
        hp, hm = hits[key]
        rp, rm = hp/bp if bp else 0, hm/bm if bm else 0
        common = min(bp, bm)
        paired.append(common*(rp-rm))
        rest = (bp-common)*rp-(bm-common)*rm
        assert abs(rest) <= abs(bp-bm)+1e-10
        correction.append(rest)
    assert isclose(fsum(actual), fsum(paired+correction), abs_tol=1e-8)
    joint = sum(bool(plus and minus) for plus, minus in base.values())
    assert joint and any(hp for hp, _ in hits.values()) and any(hm for _, hm in hits.values())
    return len(base), joint


def phase(x):
    return exp(2j*pi*x)


def check_frequencies(parents, spectral_rows):
    positions = centers = outside = 0
    for p, b in spectral_rows[:12]:
        g0, d0, n = progression(p, b)
        left = {k: left_column(p)[d0-b*k] for k in range(n) if d0-b*k in left_column(p)}
        right = {k: log(b)/L*parents[g0+p*k] for k in range(n) if g0+p*k in parents}
        roots = [phase(i/n) for i in range(n)]
        def spectrum(column, j):
            return sum(w*roots[(k*j) % n] for k, w in column.items())

        major, remainder = [], []
        for j in range(n):
            value = (spectrum(left, j).conjugate()*spectrum(right, j)).real/n
            # Integer form of distance <= 2/N from a reduced fraction of denominator <= 5.
            included = any(min((j*q-n*v) % (n*q), (n*v-j*q) % (n*q)) <= 2*q
                           for q in range(1, 6) for v in range(q) if gcd(v, q) == 1)
            (major if included else remainder).append(value)
        diagonal = sum(x*right.get(k, 0) for k, x in left.items())
        assert isclose(fsum(major+remainder), diagonal, abs_tol=1e-10)
        outside += int(abs(fsum(remainder)) > 1e-8)
        positions += n

        for q in (1, 2, 4, 5, 8, 10, 25):
            v = 0 if q == 1 else 1
            j = round(n*v/q)+2
            beta = Fraction(j, n)-Fraction(v, q)
            for data, start, step, prime, column in (
                (parents, g0, p, b, right), (left_column(p), d0, -b, p, left)
            ):
                unit_z = [z for z in range(q) if gcd(start+step*z, q) == 1]
                ram = sum(phase(Fraction(v*z, q)) for z in unit_z)
                assert abs(abs(ram)-abs(mobius(q))) < 1e-10
                physical = Counter()
                modulus = abs(step)*q
                for x, weight in data.items():
                    if not central(prime*x):
                        continue
                    assert gcd(x, modulus) == 1
                    if step > 0:
                        weight *= log(b)/L
                    physical[x % modulus] += weight*phase(float(beta)*(x-start)/step)
                units = sum(gcd(i, modulus) == 1 for i in range(modulus))
                mean = sum(physical.values())/units
                error = sum(phase(Fraction(v*z, q))*(physical[(start+step*z) % modulus]-mean)
                            for z in unit_z)
                assert abs(spectrum(column, j)-ram*mean-error) < 1e-8
                centers += 1
    assert outside
    return positions, centers, outside


def check_multiplicities():
    samples = collisions = 0
    for p, q in product((17, 31, 47), (1, 4, 5, 8, 25)):
        loads = Counter()
        labels = [b for b in range(53, 216) if gcd(b, p*q) == 1]
        for b in labels:
            g0, _, _ = progression(p, b)
            for z in range(q):
                residue = (g0+p*z) % (p*q)
                if gcd(residue, q) == 1:
                    loads[residue] += 1
        assert max(loads.values()) <= 1+(215-53)//p
        samples += sum(loads.values())
        collisions += sum(count-1 for count in loads.values())
    assert collisions
    return samples, collisions


def check_two_signs_on_one_row(parents):
    p, b = 239, 197
    g0, d0, n = progression(p, b)
    assert (g0, d0, n) == (227206, 374302, 950)
    rows = [(k, d0-b*k, g0+p*k) for k in range(n)
            if d0-b*k in left_column(p) and g0+p*k in parents]
    assert rows == [(765, 11*20327, 137*41*73), (819, 17*12527, 7*23*37*71)]
    assert parents[rows[0][2]] > 0 > parents[rows[1][2]]
    return len(rows)


def check_local_roots():
    counts = Counter()
    for target, p, b in product((A, 2*3*7*11*13*23), PRIME_P, PRIME_B):
        if p == b:
            continue
        first = target*pow(b, -1, p) % p
        left = (target-b*first)//p
        for q in (7, 11, 13, 17, 19, 23):
            roots = [k for k in range(q) if (first+p*k)*(left-b*k) % q == 0]
            assert len(roots) == 1 + int(target % q != 0)
            counts[len(roots)] += 1
    assert counts[1] and counts[2]
    return counts[1], counts[2]


if __name__ == "__main__":
    parents, semiprimes = right_columns()
    pairs, positions, hits, spectral_rows = check_rows(parents)
    print("Prime pairs, progression positions and original hits by sign:", pairs, positions, *hits)
    print("Tagged candidate groups and groups using both directions:", *check_candidate_masses(semiprimes))
    print("Fourier positions, unit centers and rows with nonzero complementary sum:",
          *check_frequencies(parents, spectral_rows))
    print("Residue samples and repeated labels:", *check_multiplicities())
    print("Opposite true hits on the displayed common progression:", check_two_signs_on_one_row(parents))
    print("Local sieve cases with one or two distinct roots:", *check_local_roots())
