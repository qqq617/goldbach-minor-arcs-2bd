"""Exact finite checks for divisor sampling and normalized Poisson residues."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

from check_172_175 import factor, mobius
from check_176_178 import phi
from check_179_181 import divisors
from check_192_195 import field
from check_200_203 import phase_table


def check_sampling():
    # Removed factors, residual left/right factors, signed marker, equation total.
    cases = ((2, 3, 5, 7, 11, 13), (3, 2, 7, 5, 11, 13),
             (1, 3, 2, 7, 5, 17), (2, 1, 7, 11, 15, 23),
             (1, 2, 5, 1, 21, 11), (2, 5, 1, 1, 3, 7),
             (5, 3, 7, 2, 1, 11), (1, 1, 5, 7, 1, 11))
    comparisons = nonreal = 0
    for r1, r2, u1, u2, marker, target in cases:
        left, base = r1*u1, r2*u2
        right = base*marker
        period = r1*right
        assert gcd(left, right) == gcd(r1*r2, marker) == 1
        modulus, gen = field(period)
        phase = phase_table(period, modulus, gen)
        inverse = pow(left, -1, right)
        for m, v in ((0, 1), (1, 1), (-2, 1), (3, 2), (2, 3), (5, 7), (-17, 4)):
            if gcd(v, marker) != 1:
                continue
            scaled = m*pow(v, -1, marker)
            frequencies = [j for j in range(0, period, r1*r2)
                           if (v*j - m*left*base) % marker == 0]
            assert len(frequencies) == u2
            for x in range(period):
                direct = sum(phase[(r1*target*inverse-x)*j % period] for j in frequencies)
                reflected = target-u1*x
                angle = scaled*reflected % marker
                expected = u2*phase[angle*(period//marker)] if reflected % u2 == 0 else 0
                assert (direct-expected) % modulus == 0
                nonreal += reflected % u2 == 0 and (2*angle) % marker != 0
                comparisons += 1
    assert nonreal
    return comparisons, nonreal


def check_gcd_masks():
    comparisons = selected = zero_modes = 0
    for left, right, d, h in ((30, 77, 6, 7), (35, 66, 5, 6),
                              (21, 110, 7, 10), (70, 33, 14, 3)):
        assert left % d == right % h == 0 and gcd(left, right) == 1
        for threshold, common_limit in product((2, 4, 9), (0, 2, 9)):
            multiples = Counter()
            for g1, g2 in product(divisors(left), divisors(right)):
                if min(left//g1, right//g2) <= threshold or gcd(g1, d)*gcd(g2, h) <= common_limit:
                    continue
                for t1, t2 in product(divisors(left//g1), divisors(right//g2)):
                    multiples[g1*g2*t1*t2] += mobius(t1)*mobius(t2)
            for nu in range(-90, 91):
                direct = min(left//gcd(left, nu), right//gcd(right, nu)) > threshold
                direct &= gcd(abs(nu), d*h) > common_limit
                expanded = sum(value for step, value in multiples.items() if nu % step == 0)
                assert expanded == direct
                assert nu != 0 or expanded == 0
                selected += direct
                zero_modes += nu == 0
                comparisons += 1
    return comparisons, selected, zero_modes


def check_joint_projection():
    checks = nonzero = 0
    for a, d, b, h, marker in ((2, 3, 5, 1, 7), (2, 7, 3, 5, 11),
                               (2, 7, 11, 1, 15), (2, 1, 7, 3, 5)):
        target, left, base = 433, a*d, b*h
        right = base*marker
        period = left*right
        modulus, gen = field(period)
        phase = phase_table(period, modulus, gen)
        phase_origin = left*target*pow(left, -1, right)
        for (m, v), limit, common_limit in product(((0, 1), (1, 1), (-2, 3), (5, 2)),
                                                   (2, 4), (1, 100)):
            if gcd(v, marker) != 1:
                continue
            retained = [nu for nu in range(period) if (v*nu-m*left*base) % marker == 0
                        and min(left//gcd(left, nu), right//gcd(right, nu)) > limit
                        and gcd(abs(nu), d*h) <= common_limit]
            folded = Counter()
            for g1, g2 in product(divisors(left), divisors(base)):
                if min(left//g1, (marker//gcd(marker, m))*(base//g2)) <= limit:
                    continue
                if gcd(g1, d)*gcd(g2, h) > common_limit:
                    continue
                for t1, t2 in product(divisors(left//g1), divisors(base//g2)):
                    u1, u2 = left//(g1*t1), base//(g2*t2)
                    folded[u1, u2] += mobius(t1)*mobius(t2)*u1*u2
            for n in range(41, 95, 3):
                direct = sum(phase[nu*(phase_origin-n) % period] for nu in retained)
                angle = m*pow(v, -1, marker)*(target-n) % marker
                count = sum(value for (u1, u2), value in folded.items()
                            if n % u1 == 0 and (target-n) % u2 == 0)
                assert (direct-count*phase[angle*(period//marker)]) % modulus == 0
                checks += 1
                nonzero += count != 0
    assert nonzero
    return checks, nonzero


def check_mertens_convolution():
    bound = 360
    prefix = [0]
    for n in range(1, bound+1):
        prefix.append(prefix[-1]+mobius(n))
    checks = 0
    for mask in (1, 2, 6, 70, 210, 2310, 30030, 49):
        allowed = [r for r in range(1, bound+1) if all(mask % p == 0 for p in factor(r))]
        direct = 0
        for n in range(1, bound+1):
            if gcd(n, mask) == 1:
                direct += mobius(n)
            assert direct == sum(prefix[n//r] for r in allowed if r <= n)
            checks += 1
    return checks


def check_vaughan():
    # Compare each coefficient of log(p) separately, including non-squarefree n.
    checks = 0
    for n, cutoff in product(range(1, 281), (1, 3, 7, 11)):
        factors = factor(n)
        for p in set(factors) | {2}:
            def mangoldt(j):
                return int(j > 1 and set(factor(j)) == {p})

            first = sum(mobius(d)*factor(n//d).get(p, 0) for d in divisors(n) if d <= cutoff)
            second = sum(mobius(d)*mangoldt(a) for d in divisors(n) if d <= cutoff
                         for a in divisors(n//d) if a <= cutoff)
            short = mangoldt(n) if n <= cutoff else 0
            last = sum(mangoldt(a)*sum(mobius(d) for d in divisors(n//a) if d > cutoff)
                       for a in divisors(n) if a > cutoff)
            assert mangoldt(n) == first-second+short+last
            checks += 1
    return checks


def check_residue_lists():
    counts = collisions = reciprocal = 0
    fractions = (Fraction(0), Fraction(1), Fraction(-1, 2), Fraction(7, 3),
                 Fraction(13), Fraction(-23), Fraction(101, 7))
    for marker, left, base in ((11, 14, 15), (35, 6, 11), (15, 14, 11), (77, 10, 9)):
        seen = {}
        for frac in fractions:
            m, v = frac.numerator, frac.denominator
            if gcd(v, marker) != 1:
                continue
            residue = m*pow(v, -1, marker) % marker
            if residue in seen:
                previous = seen[residue]
                assert (m*previous.denominator-previous.numerator*v) % marker == 0
                collisions += 1
            seen[residue] = frac
            for y in range(-9, 18):
                lhs = Fraction(m*y*pow(v, -1, marker), marker)
                rhs = Fraction(m*y, v*marker)-Fraction(m*y*pow(marker, -1, v), v)
                assert (lhs-rhs).denominator == 1
                reciprocal += 1
            if gcd(m, marker) > 1:
                continue
            outer = left*base
            for start, length in ((0, 129), (217, 413), (1432, 784)):
                targets = [n for n in range(start+1, start+length+1)
                           if (n-residue*outer) % marker == 0 and gcd(n, outer) == 1]
                estimate = Fraction(length*phi(outer), marker*outer)
                assert abs(len(targets)-estimate) <= len(divisors(outer))
                counts += 1
    assert collisions
    return counts, collisions, reciprocal


if __name__ == "__main__":
    print("Sampled Fourier kernels and nonreal retained phases:", *check_sampling())
    print("Two-gcd expansions, selected frequencies, zero modes:", *check_gcd_masks())
    print("Joint rational and gcd projections, nonzero kernels:", *check_joint_projection())
    print("Coprimality-restricted Mertens prefixes:", check_mertens_convolution())
    print("Vaughan coefficients at exact prime logarithms:", check_vaughan())
    print("Coprime frequency counts, residue collisions, reciprocity:", *check_residue_lists())
