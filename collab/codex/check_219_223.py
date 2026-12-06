"""Exact finite checks for the short progressions and Möbius identities in 219–223."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, lcm, prod

from check_172_175 import factor, mobius, ramanujan
from check_176_178 import phi
from check_179_181 import divisors
from check_192_195 import field, units
from check_200_203 import phase_table


def check_extracted_slots():
    comparisons = marker_pairs = nonzero_tails = 0
    cases = ((17, 3*5*7*11, 29, 2*13, 19), (19, 2*5*7*17, 31, 3*11, 13),
             (13, 3*7*11*17, 37, 2*5, 19*23))
    for a, d, b, h, e in cases:
        left, right = a*d, b*h
        for threshold in (e*h, e*h+1):
            for r1, r2 in product(divisors(left), divisors(right)):
                if min(left//r1, e*(right//r2)) <= threshold:
                    continue
                assert r2 % b != 0
                for cutoff in (1, 2, 4, 8, 20, 97):
                    direct = sum(mobius(d)*mobius(h)*mobius(r1//g1)*mobius(r2//g2)
                                 for g1 in divisors(r1) for g2 in divisors(r2)
                                 if left//g1 > threshold and g2 % b != 0
                                 and gcd(g1, d)*gcd(g2, h) <= cutoff)
                    if r1 % a == 0:
                        assert direct == 0
                        marker_pairs += 1
                    else:
                        r = r1*r2
                        signed = mobius(d//r1)*mobius(h//r2)
                        small = sum(mobius(g) for g in divisors(r) if g <= cutoff)
                        assert direct == signed*small
                        if r > 1:
                            tail = sum(mobius(g) for g in divisors(r) if g > cutoff)
                            assert small == -tail
                            nonzero_tails += tail != 0
                    comparisons += 1
    assert marker_pairs and nonzero_tails
    return comparisons, marker_pairs, nonzero_tails


def check_progressions():
    orientations = inversions = 0
    for a, d, b, h, e in ((2, 3, 5, 1, 7), (7, 1, 2, 1, 15), (3, 5, 7, 2, 11)):
        left, right = a*d, b*h
        for target in range(50, 501):
            if gcd(target, left*right*e) != 1:
                continue
            actual = Counter()
            from_left = Counter()
            from_right = Counter()
            for x in range(1, target//left+1):
                diff = target-left*x
                if diff and diff % right == 0:
                    y = diff//right
                    actual[left*x] = e*int(y % e == 0)-1
                if diff > 0 and left*x % right == target % right:
                    from_right[left*x] -= 1
                if diff > 0 and left*x % (e*right) == target % (e*right):
                    from_right[left*x] += e
            for y in range(1, (target-1)//right+1):
                if y*right % left == target % left:
                    from_left[target-right*y] -= 1
            for z in range(1, (target-1)//(e*right)+1):
                if z*e*right % left == target % left:
                    from_left[target-z*e*right] += e
            assert actual == from_left == from_right
            orientations += 1
            restored = Counter()
            for k in divisors(target):
                for x in range(1, (target//k-1)//left+1):
                    remainder = target//k-left*x
                    if remainder % (e*right) == 0:
                        restored[k*x, k*(remainder//(e*right))] += mobius(k)
            expected = Counter({(x, (target-left*x)//(e*right)): 1
                                for x in range(1, (target-1)//left+1)
                                if (target-left*x) % (e*right) == 0 and gcd(left*x, target) == 1})
            assert expected == +restored and all(v >= 0 for v in restored.values())
            inversions += sum(expected.values())
    return orientations, inversions


def check_markers_and_exponents():
    totals = []
    for window in ((3, 5, 7), (2, 11)):
        comparisons = repeated = 0
        for n in range(1, 801):
            direct = mobius(n) if any(n % p == 0 for p in window) else 0
            canonical = 0
            for p in window:
                if n % p == 0:
                    rest = n//p
                    least = min((q for q in window if rest % q == 0), default=n+100)
                    if p < least:
                        canonical -= mobius(rest)
                    repeated += rest % p == 0
            assert direct == canonical
            comparisons += 1
        totals.append((comparisons, repeated))
    f = Fraction
    d, a, pmin, pmax = map(f, (".480", ".074", ".035", ".037"))
    assert 2*f(".5208")-f(".058") == f(".9836")
    assert 6*f(".059")+7*f(".5208") == f("3.9996")
    assert 2*f(".4665")+a-f(".011") == f(".996")
    assert 6*f(".0236")+7*f(".4665")+8*a == f("3.9991")
    assert 2*d-pmin+a == f(".999") and 5*f(".002")+7*d+pmax+8*a == f("3.999")
    assert 1+2*f(".160")-f(".80") < f(".5208")
    assert a+2*f(".005")+f("1.5")*(f(".509")+f(".10")) == f(".9975")
    assert f(".073")+f(".4445")+f(".449")+f(".058")+f(".06") == f("1.0845")
    return totals


def check_vaughan():
    comparisons = repeated_factors = 0
    for n in range(1, 601):
        pairs = [(r, s, mobius(r)*mobius(s)) for r in divisors(n) for s in divisors(n//r)]
        for cutoff in (1, 2, 5, 9, 16):
            short = sum(value for r, s, value in pairs if max(r, s) <= cutoff)
            long = sum(value for r, s, value in pairs if min(r, s) > cutoff)
            assert mobius(n) == 2*mobius(n)*int(n <= cutoff)-short+long
            repeated_factors += any(gcd(r, s) > 1 and value and min(r, s) > cutoff
                                    for r, s, value in pairs)
            comparisons += 1
    assert repeated_factors
    return comparisons, repeated_factors


def check_rectangles():
    comparisons = axes = 0
    for q in (4, 6, 9, 10, 15, 21):
        prime, gen = field(q)
        phase = phase_table(q, prime, gen)
        unit = units(q)
        for c in unit:
            coeff = {}
            for m, n in product(range(q), repeat=2):
                kloosterman = sum(phase[(m*u+n*c*pow(u, -1, q)) % q] for u in unit)
                coeff[m, n] = (phi(q)*kloosterman-ramanujan(q, m)*ramanujan(q, n)) % prime
                if m == 0 or n == 0:
                    assert coeff[m, n] == 0
                    axes += 1
            for start, length, offset, width in ((0, q, 1, 3), (2, 2*q+3, -3, q+2),
                                                   (-4, 3, q, 2*q+1), (1, 0, 0, q)):
                first, second = range(start, start+length), range(offset, offset+width)
                direct = (phi(q)*sum(u*x % q == c for u in first for x in second)
                          - sum(gcd(u, q) == 1 for u in first)*sum(gcd(x, q) == 1 for x in second))
                fft1 = [sum(phase[-m*u % q] for u in first) for m in range(q)]
                fft2 = [sum(phase[-n*x % q] for x in second) for n in range(q)]
                fourier = sum(value*fft1[m]*fft2[n] for (m, n), value in coeff.items())
                assert (q*q*direct-fourier) % prime == 0
                comparisons += 1
    return comparisons, axes


def check_divisor_orbits():
    comparisons = four_term = two_term = ties = 0
    for t in range(2, 601):
        factors = factor(t)
        small = sorted(p for p in factors if p <= 13)
        if not small:
            continue
        selected = small[:2]
        marker = prod(selected)
        for lo, hi in ((2, 14), (4, 28), (6, 31), (11, 53), (2, 130)):
            original = Counter()
            grouped = Counter()
            for h in divisors(t):
                if lo < h <= hi and mobius(h):
                    for p, power in factor(t//h).items():
                        original[p] += mobius(h)*power
            for u in divisors(t):
                if gcd(u, marker) != 1 or not mobius(u):
                    continue
                active = [d for d in divisors(marker) if lo < u*d <= hi]
                edge = (u <= lo < u*marker) or (u <= hi < u*marker)
                if edge:
                    for d in active:
                        for p, power in factor(t//(u*d)).items():
                            grouped[p] += mobius(u)*mobius(d)*power
                elif active:
                    assert len(active) == len(divisors(marker))
                    if len(selected) == 1:
                        grouped[selected[0]] += mobius(u)
                        two_term += 1
                    else:
                        four_term += 1
                ties += u in (lo, hi) or u*marker in (lo, hi)
            assert original == grouped
            comparisons += 1
    assert four_term and two_term and ties
    return comparisons, four_term, two_term, ties


def check_left_parent_cut():
    checks = shared_primes = 0
    cutoff, window = 16, (2, 3, 5, 7)
    # Compare the coefficient of each log(prime) in the small-parent identity.
    for v in range(24, 301):
        factors = factor(v)
        small = [p for p in window if v % p == 0]
        detected = sum(-mobius(g) for g in divisors(prod(small)) if g > 1)
        assert detected == int(bool(small))
        for p in factors:
            actual = detected*sum(mobius(d)*factor(v//d).get(p, 0)
                                  for d in divisors(v) if d > cutoff)
            mangoldt = int(len(factors) == 1)
            short = 0
            for g in divisors(prod(window)):
                if g == 1:
                    continue
                for d in range(1, cutoff+1):
                    if v % lcm(d, g) == 0:
                        short -= mobius(g)*mobius(d)*factor(v//d).get(p, 0)
                        shared_primes += gcd(d, g) != 1
            assert actual == detected*mangoldt-short
            checks += 1
    assert shared_primes
    return checks, shared_primes


def check_sieve_roots():
    roots = bounds = 0
    for a, b, e, pj, target in ((17, 23, 13, 3**2, 2*11*19),
                                 (19, 31, 17, 5, 2*7*23)):
        slope = b*e*pj
        t0 = target*pow(slope, -1, a) % a
        v0 = (target-slope*t0)//a
        good = [p for p in (3, 5, 7, 11) if gcd(p, a*slope*target) == 1]
        for count in range(len(good)+1):
            for chosen in combinations(good, count):
                mod = prod(chosen)
                hits = sum(all((v0+slope*i)*(t0-a*i) % p == 0 for p in chosen)
                           for i in range(mod))
                assert hits == 2**count
                roots += 1
        for i in range(-120, 121):
            hits = sum((v0+slope*i)*(t0-a*i) % p == 0 for p in good)
            for cutoff in (0, 2, 4):
                upper = sum((-1)**j*comb(hits, j) for j in range(min(cutoff, hits)+1))
                assert upper >= int(hits == 0)
                bounds += 1
    return roots, bounds


if __name__ == "__main__":
    print("Extracted slots, paired markers, nonzero tails:", *check_extracted_slots())
    print("Progression identities and restored coprime rows:", *check_progressions())
    print("Canonical prime markers and exponent margins:", check_markers_and_exponents())
    print("Mobius convolution identities and repeated factors:", *check_vaughan())
    print("Rectangle reconstructions and vanishing axes:", *check_rectangles())
    print("Divisor orbits, complete quadruples, pairs, endpoint ties:", *check_divisor_orbits())
    print("Left-parent coefficients and overlapping divisors:", *check_left_parent_cut())
    print("CRT root products and Bonferroni inequalities:", *check_sieve_roots())
