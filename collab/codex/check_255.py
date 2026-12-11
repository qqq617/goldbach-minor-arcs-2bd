"""Finite checks for the balanced triple and the free right variable in note 255."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt

from check_254 import close, kloosterman, mobius, phi, prime_factors


@cache
def divisors(n):
    small = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return tuple(small + [n//d for d in reversed(small) if d*d != n])


def check_periods():
    count = shared = 0
    for shift, s, y, w in product(range(4, 33, 2), range(2, 13), range(2, 13), range(1, 10)):
        q = s*y
        if mobius(s) == 0 or gcd(shift, q) != 1 or gcd(w, shift*q) != 1:
            continue
        actual = sum(gcd(z, shift) == 1 and (w*z-shift) % q == 0 for z in range(shift*q))
        assert actual == phi(shift)
        assert Fraction(actual, shift*q) == Fraction(phi(shift), shift*s*y)
        count += 1
        shared += gcd(s, y) != 1
    return count, shared


def continuous_z_weight(w, n_min, n_max):
    lo = max(Fraction(2), Fraction(n_min, w))
    hi = min(Fraction(21), Fraction(n_max, w))
    if lo >= hi:
        return Fraction()
    # Integral of (1+z) dz over the same two cutoffs as the integer row.
    return hi-lo + (hi**2-lo**2)/2


def check_box(shift, r, s):
    n_min, n_max = shift//5, shift-shift//7
    xs, ys = range(3, 11), range(3, 17)
    area = {x: continuous_z_weight(r*x, n_min, n_max) for x in xs}
    direct = defaultdict(int)
    expected_density = defaultdict(Fraction)
    shared_solutions = 0
    for x, y in product(xs, ys):
        q = s*y
        # Count the original integer rows. The coprimality of r*x with q follows.
        for z in range(3, 22):
            n = r*x*z
            if (n_min <= n <= n_max and gcd(n, shift) == gcd(y, shift) == 1
                    and (shift-n) % q == 0):
                direct[x, y] += 1+z
                shared_solutions += gcd(s, y) > 1
        if gcd(r*x, shift) == gcd(q, shift*r*x) == 1:
            expected_density[x, y] = Fraction(phi(shift), shift*q)

    # Expand all three coprimality masks, keeping the d in the primitive modulus test.
    divisors_of_shift = [(d, mobius(d)) for d in divisors(shift) if mobius(d)]
    x_terms = [term for term in divisors_of_shift if term[0] <= 10]
    y_terms = [term for term in divisors_of_shift if term[0] <= 16]
    expanded = defaultdict(int)
    expanded_density = defaultdict(Fraction)
    # Even when d > 21 there is a continuous 1/d zero mode to include.
    for (i, mu_i), (j, mu_j), (d, mu_d) in product(x_terms, y_terms, divisors_of_shift):
        r0, s0 = r*i*d, s*j
        if gcd(r0, s0) != 1:
            continue
        coeff = mu_i*mu_j*mu_d
        for xp, yp in product(range(2//i+1, 10//i+1), range(2//j+1, 16//j+1)):
            c, q = r0*xp, s0*yp
            if gcd(c, q) != 1:
                continue
            x, y = i*xp, j*yp
            expanded_density[x, y] += Fraction(coeff, d*q)
            target = shift*pow(c, -1, q) % q
            lo = max(2//d+1, (n_min+c-1)//c)
            hi = min(21//d, n_max//c)
            first = lo+(target-lo) % q
            for zp in range(first, hi+1, q):
                expanded[x, y] += coeff*(1+d*zp)

    centre = Fraction()
    for x, y in product(xs, ys):
        assert expanded[x, y] == direct[x, y], (shift, r, s, x, y)
        assert expanded_density[x, y] == expected_density[x, y], (shift, r, s, x, y)
        centre += (x+2)*(y+3)*area[x]*expanded_density[x, y]
    return centre, len(xs)*len(ys), shared_solutions


def check_integer_rows():
    shifts = (370, 406, 418, 442, 518, 598, 682, 826, 874, 1816, 4448)
    es = (3, 5, 7, 9, 11, 15, 21)
    labels = rows = shared = shared_composite = 0
    for shift, a, x3 in product(shifts, (3, 5, 7), (3, 5, 7)):
        r = a*x3
        if gcd(r, shift) != 1:
            continue
        centres = Fraction()
        for s in es:
            if not mobius(s) or gcd(s, shift) != 1:
                continue
            value, tested, solutions = check_box(shift, r, s)
            centres += mobius(s)*value
            rows += tested
            shared += solutions
            if len(prime_factors(s)) > 1:
                shared_composite += solutions
        factored = Fraction()
        for x in range(3, 11):
            if gcd(r*x, shift) != 1:
                continue
            excluded = shift*r*x
            b_sum = sum((Fraction(y+3, y) for y in range(3, 17)
                         if gcd(y, excluded) == 1), Fraction())
            e_sum = sum((Fraction(mobius(s), s) for s in es if gcd(s, excluded) == 1), Fraction())
            integral = continuous_z_weight(r*x, shift//5, shift-shift//7)
            factored += Fraction(phi(shift), shift) * (x+2) * integral * b_sum * e_sum
        assert centres == factored, (shift, a, x3)
        labels += 1
    assert 0 < shared_composite < shared
    return labels, rows, shared, shared_composite


def check_restricted_harmonic_sum():
    count = 0
    for t in (1, 10, 27, 42, 105, 330):
        for limit in range(1, 65):
            direct = sum((Fraction(mobius(n), n) for n in range(1, limit+1)
                          if gcd(n, t) == 1), Fraction())
            restricted = sum(
                (Fraction(mobius(h), d*h)
                 for d in range(1, limit+1) if all(t % p == 0 for p in prime_factors(d))
                 for h in range(1, limit//d+1)), Fraction()
            )
            assert direct == restricted
            count += 1
    return count


def check_twisted_index_reduction():
    count = lowered = 0
    for shift, c, s, m, h in product((30, 42), range(2, 30), (3, 5, 7), (2, 4, 6, 9), (-3, -2, 2, 3)):
        if gcd(c, s) != 1:
            continue
        direct = kloosterman(m, -shift*h*pow(s, -1, c), c)
        reduced = 0j
        nontrivial = False
        for d in divisors(gcd(m, gcd(shift*h, c))):
            da = gcd(d, shift)
            d0 = d//da
            k = (m//d)*(abs(h)//d0)
            for v in divisors(gcd(shift//da, gcd(k, c//d))):
                if not mobius(v):
                    continue
                new_c = c//(d*v)
                fixed = shift//(da*v)
                index = k//v if h < 0 else -k//v
                inv_s = pow(s, -1, new_c)
                reduced += mobius(v)*d*v*kloosterman(fixed*inv_s, index, new_c)
                nontrivial |= d0 > 1 or v > 1
        close(reduced, direct)
        lowered += nontrivial
        count += 1
    return count, lowered


if __name__ == "__main__":
    periods, shared_periods = check_periods()
    labels, rows, shared_solutions, composite = check_integer_rows()
    harmonic = check_restricted_harmonic_sum()
    transforms, lowered = check_twisted_index_reduction()
    print(f"Complete periods: {periods}, with shared b and e primes: {shared_periods}")
    print(f"Tagged integer rows and exact densities: {rows}, signed centres: {labels}")
    print(f"Physical solutions with shared b and e primes: {shared_solutions}, composite e: {composite}")
    print(f"Restricted harmonic prefix identities: {harmonic}")
    print(f"Twisted Selberg identities: {transforms}, with d0 or v greater than one: {lowered}")
