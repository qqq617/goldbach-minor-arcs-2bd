"""Exact checks of the two varying marked primes in note 266."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd

from check_254 import mobius
from check_256 import divisors


def check_merged_phases():
    counts = Counter()
    # Red primes are 2, 3, 7, 11. Blue primes are 5, 13.
    labels = list(product((5, 13), (3, 7, 11), (1, 2, 3, 7), (1, 5, 13)))
    for delta, k, t in product((1, 2, 4), (5, 7, 17), (7, 13, 19)):
        terms = []
        for p, other, j, d in labels:
            if (p-other) % delta or gcd(p*other, delta) != 1:
                continue
            r, s = other*j, p*d
            h = (-3, -1, 1, 2, 3)[(p+2*other+d+j) % 5]
            fh = (p-other)//delta*h
            unit = gcd(r*k, s*t) == 1
            phase = Fraction(29*fh*pow(r*k, -1, s*t), s*t) if unit else None
            terms.append((p, other, r, s, fh, phase))
        for left, right in product(terms, repeat=2):
            p, other, r, s, fh, phase = left
            p2, other2, r2, s2, fh2, phase2 = right
            modulus, multiplier = s*s2*t, r*r2*k
            assert (gcd(multiplier, modulus) == 1) == (phase is not None and phase2 is not None)
            counts["unit masks"] += 1
            if phase is None or phase2 is None:
                continue
            numerator = fh*r2*s2-fh2*r*s
            merged = Fraction(29*numerator*pow(multiplier, -1, modulus), modulus)
            assert (phase-phase2-merged).denominator == 1
            counts["merged phases"] += 1
            counts["both short primes vary"] += p != p2 and other != other2
            counts["shared factors on both colours"] += gcd(r, r2) > 1 and gcd(s, s2) > 1
    assert counts["both short primes vary"] and counts["shared factors on both colours"]
    return counts


def check_reduced_diagonal():
    counts = Counter()
    height = 7
    frequencies = [h for h in range(-height, height+1) if h]
    for delta in (1, 2, 4):
        reduced = Counter()
        denominators = defaultdict(list)
        phases = Counter()
        for p, other, j, d in product((3, 5, 7, 11), (3, 5, 7, 11), range(1, 7), range(1, 6)):
            if p == other or (p-other) % delta or gcd(other*j, p*d) != 1:
                continue
            f, x = (p-other)//delta, p*other*j*d
            common = gcd(f, x)
            slope = Fraction(f, x)
            b = slope.denominator
            assert gcd(f, p*other) == 1 and b % (p*other) == 0
            assert b == x//common and len(divisors(b)) <= 4*len(divisors(j))*len(divisors(d))
            denominators[b].append(f)
            reduced[slope] += 1
            for h in frequencies:
                phases[h*slope] += 1
            counts["short-prime labels"] += 1
            counts["nontrivial denominator reductions"] += common > 1
        for b, differences in denominators.items():
            max_divisors = max(len(divisors(abs(f))) for f in differences)
            assert len(differences) <= len(divisors(b))**3 * max_divisors**2

        energy = 0
        for (a, count_a), (b, count_b) in product(reduced.items(), repeat=2):
            left, right = a.numerator*b.denominator, b.numerator*a.denominator
            step = gcd(left, right)
            max_step = max(abs(left), abs(right))//step
            exact = 2*(height//max_step)
            den_gcd = gcd(a.denominator, b.denominator)
            bound = Fraction(2*height*den_gcd, max(a.denominator, b.denominator))
            assert exact <= bound
            if exact:
                assert (abs(right)//step) % (a.denominator//den_gcd) == 0
                assert (abs(left)//step) % (b.denominator//den_gcd) == 0
            energy += exact*count_a*count_b
            counts["pairs of reduced slopes"] += 1
        assert energy == sum(n*n for n in phases.values())
        counts["exact diagonal frequency pairs"] += energy
    assert counts["nontrivial denominator reductions"]
    for z in (1, 2, 7, 16, 49, 96):
        total = sum(Fraction(gcd(a, b), max(a, b)) for a, b in product(range(1, z+1), repeat=2))
        assert total <= 2*sum(len(divisors(n)) for n in range(1, z+1))-z
    return counts


def check_difference_norms():
    # Pool opposite signs separately, exactly as for a_sp = ±a_0.
    terms = []
    for p, other, j, d, h in product((5, 13), (3, 7), (1, 2, 3), (1, 5), (-2, -1, 1, 2)):
        r, s = other*j, p*d
        terms.append((r, s, (p-other)//2*h, (-1)**((r+s+h) % 2)))
    fine, coarse = Counter(), Counter()
    for (r, s, a, w), (r2, s2, a2, w2) in product(terms, repeat=2):
        u = a*r2*s2-a2*r*s
        if u:
            fine[u, r*r2, s*s2] += w*w2
            coarse[u, (r*s)*(r2*s2)] += 1
    by_product = Counter()
    for (u, r, s), w in fine.items():
        by_product[u, r*s] += abs(w)
    assert all(total <= coarse[label] for label, total in by_product.items())
    counts = Counter()
    for nu, sign in product(range(1, 38), (-1, 1)):
        finer = sum(w*w for (u, _, _), w in fine.items() if sign*u > 0 and u % nu == 0)
        coarser = sum(w*w for (u, _), w in coarse.items() if sign*u > 0 and u % nu == 0)
        assert 0 <= finer <= coarser
        counts["signed divisibility norms"] += 1
    return counts


def check_rough_left_weight():
    counts = Counter()
    for lower in (2, 3, 4, 6, 9):
        cutoff = lower*lower
        for a in range(cutoff+1, 3001):
            prime_divisors = [p for p in divisors(a) if p > 1 and len(divisors(p)) == 2]
            if prime_divisors[0] <= lower:
                continue
            short_count = sum(p <= cutoff for p in prime_divisors)
            actual = sum(mobius(d) for d in divisors(a) if d <= cutoff)
            assert actual == 1-short_count
            counts["rough cofactor weights"] += 1
            counts["exactly vanishing rough weights"] += short_count == 1
    return counts


if __name__ == "__main__":
    counts = (check_merged_phases() + check_reduced_diagonal()
              + check_difference_norms() + check_rough_left_weight())
    for name, count in counts.items():
        print(f"{name}: {count:,}")
