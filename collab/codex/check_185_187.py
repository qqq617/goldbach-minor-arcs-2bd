"""Finite checks for the moving cutoff, the matching constants and the two sieves."""

from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from math import comb, gcd, log, prod

from check_172_175 import factor, mobius, primes_through
from check_176_178 import phi
from check_179_181 import divisors, truncated_weight


def check_exponents_and_matching():
    f = Fraction
    # Degrees of b^7 e^8 u^5 when be is restricted first.
    for j, b, width, slack in (
        (3, f(7, 16), f(1, 512), f(1, 192)),
        (4, f(29, 64), f(1, 64), f(1, 64)),
        (5, f(29, 64), f(3, 128), f(1, 64)),
    ):
        assert b - 8*width - f(5, 4*j) == slack > f(1, 400)
    assert 5*f(".074") + 7*f(".450") + 8*(f(".059") + f(1, 2000)) == f("3.996")
    assert 2*f(".450") + f(".059") + f(1, 2000) < 1
    assert 5*f(".059") + 7*f(1001, 2000) + f(".20") == f("3.9985")
    assert 2*f(1001, 2000) - f(".12") == f(".881")
    assert 4 / (3 * f(9, 8)**2) == f(256, 243) > 1
    assert 5*f(".15") + 7*f(".449") + 8*f(".059") > 4
    # log(1+h) lies between h/(1+h) and h for h>0.
    assert f(1, 30) / f(".50") > f(1, 28) * f(1, 31) / f(".489")
    with localcontext() as ctx:
        ctx.prec = 64
        split = Decimal(2) / 5
        gamma = 2 / (2 + 3*Decimal(1).exp())
        logit_difference = (split*(1-gamma)/(gamma*(1-split))).ln()
        assert abs(logit_difference - 1) < Decimal("1e-60")
        assert 0 < gamma < split < Decimal(".5")
        assert (1-gamma)*Decimal(".059") < Decimal(".050")
    return float(gamma)


def check_moving_cutoff():
    cutoff = 19
    lows = {29: 8, 31: 9, 37: 11}
    budget = 31**7 * 7**5 * 15**8
    shifts = (11628, 14518, 16410, 77*97 + 31*15*17, 77*97 + 31*13*19)
    primes = primes_through(max(shifts) // (cutoff+1))
    prime_set = set(primes)
    direct, regrouped = Counter(), Counter()
    cases = centers = equal_endpoints = 0
    signs = set()
    modes = set()
    for shift in shifts:
        for b, low in lows.items():
            if shift % b == 0:
                continue
            for a in range(cutoff+1, 501):
                roots = factor(a)
                u = min(roots)
                if u <= 4 or mobius(a) == 0:
                    continue
                high = max(e for e in range(cutoff+1) if b**7*u**5*e**8 <= budget)
                modes.add("empty" if high <= low else "full" if high == cutoff else "partial")
                j, k = len(roots), sum(r <= cutoff for r in roots)
                for p in primes:
                    n = a*p
                    if p <= cutoff or not shift <= 3*n <= 2*shift or gcd(n, shift) != 1:
                        continue
                    # Check both expressions even when n does not lie on the progression.
                    center = sum(Fraction(mobius(e), phi(b*e)) for e in range(low+1, high+1)
                                 if gcd(e, shift) == 1 and gcd(n, b*e) == 1)
                    harmonic = sum(Fraction(mobius(e), phi(e)) for e in range(low+1, high+1)
                                   if gcd(e, shift*n) == 1)
                    assert center == Fraction(int(n % b != 0), b-1) * harmonic
                    centers += 1
                    if (shift-n) % b:
                        continue
                    for e in divisors((shift-n)//b):
                        if low < e <= high and mobius(e):
                            direct[shift, b, p, j, k] += (k-1)*mobius(e)
                            signs.add(mobius(e))
                            equal_endpoints += b**7*u**5*e**8 == budget
                            cases += 1
            # Independently enumerate the original right products first, then split n=u(vp).
            for e in range(low+1, cutoff+1):
                if not mobius(e):
                    continue
                for t in range(1, shift//(b*e)+1):
                    n = shift-b*e*t
                    if not shift <= 3*n <= 2*shift or gcd(n, shift) != 1:
                        continue
                    for u in factor(n):
                        if u <= 4 or b**7*u**5*e**8 > budget:
                            continue
                        m = n//u
                        for v in divisors(m):
                            p = m//v
                            if p <= cutoff or p not in prime_set or not cutoff < u*v <= 500:
                                continue
                            roots = factor(v)
                            if not mobius(v) or (roots and min(roots) <= u):
                                continue
                            j = 1+len(roots)
                            k = int(u <= cutoff) + sum(r <= cutoff for r in roots)
                            regrouped[shift, b, p, j, k] += (k-1)*mobius(e)
    assert direct == regrouped
    assert equal_endpoints > 0
    assert signs == {-1, 1}
    assert modes == {"empty", "partial", "full"}
    return cases, len(direct), centers, equal_endpoints


def check_sieve_and_centers():
    small = (2, 3, 5, 7)
    ds = divisors(prod(small))
    remainders = centers = 0
    for t in range(1, 601):
        count = sum(t % p == 0 for p in small)
        for h in range(len(small)+1):
            approximation = sum(mobius(d) for d in ds if t % d == 0 and len(factor(d)) <= h)
            error = int(count == 0) - approximation
            expected = (-1)**(h+1)*comb(count-1, h) if count > h else 0
            assert error == expected
            remainders += 1
    for shift in (2, 30, 182, 714):
        for n in (53, 313, 283*809, 5*41, 11*43):
            allowed = [p for p in small if (shift*n) % p]
            local = prod((1-Fraction(1, p-1) for p in allowed), start=Fraction(1))
            for b in (809, 811):
                for e in (367, 11*37, 13*31):
                    summed = sum(Fraction(mobius(d), phi(b*e*d)) for d in ds
                                 if gcd(b*e*d, shift*n) == 1)
                    assert summed == int(gcd(b*e, shift*n) == 1)*local/phi(b*e)
                    centers += 1
    return remainders, centers


@cache
def prime_and_rough(n):
    roots = factor(n)
    return roots == {n: 1}, min(roots) > 5


def check_fixed_shifts(gamma):
    low, high = 100, 800
    families = {}
    for e in range(351, 551):
        roots = sorted(factor(e))
        if e == roots[0]:
            families[e] = 1
        elif len(roots) == 2 and prod(roots) == e:
            r, s = roots
            if r > 5 and gamma < log(r)/log(e) <= .4 and s <= low:
                families[e] = -1
    pairs = ((b, e, t) for b in (809, 811) for e in families for t in range(821, 1032, 2))
    signed = defaultdict(Counter)
    signs_per_shift = defaultdict(set)
    rows = prime_rows = projections = 0
    for b, e, t in pairs:
        m = b*e*t
        tp, tr = prime_and_rough(t)
        for shift in range(620000000, 620000060, 2):
            n = shift-m
            if not shift <= 3*n <= 2*shift or gcd(n, shift) != 1:
                continue
            for a in (821, 823, 827, 829):
                if n % a:
                    continue
                v = n//a
                vp, vr = prime_and_rough(v)
                sigma = families[e]
                assert sigma == -mobius(e) and truncated_weight(a, high) == -1
                if tp:
                    critical = [d for d in divisors(e*t) if low < d <= high and mobius(d)]
                    assert critical == [e]
                    assert truncated_weight(e*t, high) - truncated_weight(e*t, low) == sigma
                    prime_rows += 1
                for d in divisors(30):
                    assert ((shift-m) % (a*d) == 0) == (v % d == 0)
                    projections += 1
                if vp and tp:
                    signs_per_shift[shift].add(sigma)
                # Preserve both logarithms by retaining their exact arguments.
                totals = signed[shift, b, v]
                for label, keep in (("PP", vp and tp), ("RP", vr and tp), ("PR", vp and tr),
                                    ("RR", vr and tr), ("CC", vr and not vp and tr and not tp)):
                    if keep:
                        totals[label] += sigma
                rows += 1
    for totals in signed.values():
        assert totals["CC"] == totals["RR"] - totals["PR"] - totals["RP"] + totals["PP"]
    both = sum(signs == {-1, 1} for signs in signs_per_shift.values())
    assert both and prime_rows and any(t["CC"] for t in signed.values())
    return rows, prime_rows, both, projections


if __name__ == "__main__":
    matching_endpoint = check_exponents_and_matching()
    print("Moving-cutoff rows, weighted identities, unit centers, exact endpoints:",
          *check_moving_cutoff())
    print("Bonferroni remainders, local sieve products:", *check_sieve_and_centers())
    print("Fixed-shift rows, prime complements, shifts with both PP signs, congruences:",
          *check_fixed_shifts(matching_endpoint))
