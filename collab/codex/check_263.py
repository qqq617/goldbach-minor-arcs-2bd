"""Exact finite checks for the spectral reduction in note 263."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from random import Random

from check_254 import mobius
from check_256 import divisors
from check_258 import prefix, prime


def check_crt():
    counts = Counter()
    for q1, y, s in product((9, 12, 15, 18, 25, 27, 35), (4, 6, 9, 10, 14, 21), (2, 3, 5, 6, 7)):
        q2 = y*s
        delta = gcd(q1, q2)
        d1 = gcd(delta, y)
        d2 = delta//d1
        k, t, d = q1//delta, y//d1, s//d2
        assert s % d2 == 0 and gcd(t, d2) == 1 and t*d == q2//delta
        for v1, v2 in product((3, 5, 7, 11, 13), repeat=2):
            if v1 == v2 or (v1-v2) % delta or gcd(v1, q1) != 1 or gcd(v2, q2) != 1:
                continue
            for shift in (17, -19):
                left = shift*pow(v1, -1, q1) % q1
                right = shift*pow(v2, -1, q2) % q2
                root = left + q1*((right-left)//delta*pow(k, -1, t*d) % (t*d))
                assert v1*root % q1 == shift % q1 and v2*root % q2 == shift % q2
                phase = F(shift, delta*v1*k*t*d)
                phase += F(shift*((v1-v2)//delta)*pow(v2*k, -1, v1*t*d), v1*t*d)
                assert (phase-F(root, lcm(q1, q2))).denominator == 1
                counts["CRT phases"] += 1
                counts["delta not dividing second factor"] += s % delta != 0
                counts["t shares a factor with d"] += gcd(t, d) > 1
    assert counts["delta not dividing second factor"] and counts["t shares a factor with d"]
    return counts


def check_spectral_coefficients():
    counts = Counter()
    for size, height in ((4, 2), (7, 5), (11, 11)):
        v1, v2 = 3, 5
        ds = [d for d in range(size+1, 2*size+1) if d % v2]
        hs = [h for h in range(-height, height+1) if h]
        direct = Counter()
        counted_by_gcd = Counter()
        for d, other in product(ds, repeat=2):
            for h, h2 in product(hs, repeat=2):
                u = h*other-h2*d
                if u:
                    direct[u, v1*d*other] += 1
        for common in range(1, 2*size+1):
            reduced = [d//common for d in ds if d % common == 0]
            for l1, l2 in product(reduced, repeat=2):
                if gcd(l1, l2) != 1:
                    continue
                for v in range(-height*(l1+l2), height*(l1+l2)+1):
                    if not v:
                        continue
                    hits = 0
                    for h in hs:
                        candidate = h*l2-v
                        if candidate % l1 == 0 and candidate//l1 in hs:
                            hits += 1
                    if hits:
                        assert hits <= 1+2*height//max(l1, l2)
                        counted_by_gcd[common*v, v1*common**2*l1*l2] += hits
        assert direct == counted_by_gcd
        for j in (1, 2, 3, 5, 6, 7, 10, 18, 35):
            norm = sum(weight**2 for (u, _), weight in direct.items() if u % j == 0)
            # Independent count of ordered pairs of representations at a given product.
            pairs = 0
            for (u, m), multiplicity in counted_by_gcd.items():
                if u % j == 0:
                    pairs += direct[u, m]*multiplicity
            assert pairs == norm
            counts["divisibility norms"] += 1
        for t, k in ((7, 13), (9, 11), (14, 17)):
            original, spectral = Counter(), Counter()
            for d, other in product(ds, repeat=2):
                modulus = v1*t*d*other
                if gcd(v2*k, modulus) != 1:
                    continue
                for h, h2 in product(hs, repeat=2):
                    if h*other == h2*d:
                        continue
                    p1 = F(23*h*pow(v2*k, -1, v1*t*d), v1*t*d)
                    p2 = F(23*h2*pow(v2*k, -1, v1*t*other), v1*t*other)
                    original[(p1-p2) % 1] += 1
            for (u, m), weight in direct.items():
                if gcd(v2*k, t*m) == 1:
                    phase = F(23*u*pow(v2*k, -1, t*m), t*m)
                    spectral[phase % 1] += weight
            assert original == spectral
            counts["terms in rational phase histograms"] += sum(original.values())
        counts["nonzero difference-product bins"] += len(direct)
    return counts


def subsets(values):
    for size in range(len(values)+1):
        for chosen in combinations(values, size):
            yield sum(chosen), (-1)**size


def check_shapes():
    # Prime sizes in units of 1/8000 of log A. Equal sizes can be distinct primes.
    rng = Random(263)
    examples = [(160, (340, 3500)), (160, (340, 1747, 1753)),
                (160, (1840, 2000)), (160, (300, 3540)),
                (160, (490, 1620, 1730)), (160, (1110, 1350, 1380))]
    for _ in range(5500):
        r = rng.randint(152, 168)
        total = rng.randint(3998, 4000)-r
        cuts = sorted(rng.sample(range(1, total), rng.randint(1, 6)))
        edges = [0, *cuts, total]
        examples.append((r, tuple(b-a for a, b in zip(edges, edges[1:]))))
    counts = Counter()
    for r, factors in examples:
        total = r+sum(factors)
        if not 3832 <= sum(factors) <= 3848:
            continue
        indexed = list(enumerate((r, *factors)))
        small = sorted((item for item in indexed if item[1] <= 1000), key=lambda t: (t[1], t[0]))
        big = sorted((v, i) for i, v in indexed if v > 1000)
        b0 = sum(v for _, v in small)
        cutoff = 492-r
        coefficient = sum(sign for size, sign in subsets(factors) if size <= cutoff)
        if coefficient:
            assert max(factors) < 3508
        if b0 >= 508:
            chosen, subtotal = set(), 0
            for i, v in small:
                chosen.add(i)
                subtotal += v
                if subtotal >= 508:
                    break
            counts["ordered small prefix"] += 1
        elif big and big[0][0] <= 1742:
            chosen = {big[0][1]}
            counts["smallest large prime"] += 1
        else:
            if coefficient:
                assert len(big) in (1, 2)
                assert b0 == r or 492 < b0 < 508
                if len(big) == 1:
                    assert b0 != r and 3484 < big[0][0] < 3508
                    counts["one large prime"] += 1
                elif b0 != r:
                    assert all(1742 < v < 1766 for v, _ in big)
                    counts["two endpoint primes"] += 1
                else:
                    assert all(1742 < v <= 2106 for v, _ in big) and coefficient == 1
                    counts["pure semiprime"] += 1
            continue
        alpha = total-sum(v for i, v in indexed if i in chosen)
        assert 2254 <= alpha <= 3496
        left = [v for i, v in indexed if i and i in chosen]
        right = [v for i, v in indexed if i and i not in chosen]
        factored = sum(x*y for u, x in subsets(left) for v, y in subsets(right) if r+u+v <= 492)
        assert coefficient == factored
        for short in (0, 90, 250, 499, 500):
            rho = alpha+short if alpha <= 2875 else alpha
            omega = total+short
            assert rho+omega < 8000
            assert 1750+5*omega-3*rho < 16000
            assert 2*rho-omega < 4000
    assert all(counts[key] for key in ("one large prime", "two endpoint primes", "pure semiprime"))
    return counts


def check_integer_rows():
    counts = Counter()
    primes = (3, 5, 7, 11, 13, 17, 23, 29, 37, 41, 43)
    for r in (3, 5, 7):
        pool = tuple(p for p in primes if p != r)
        for number in (1, 2, 3):
            for factors in combinations(pool, number):
                w = prod(factors)
                if w <= 31:
                    continue
                b = r*w
                small = tuple(sorted([r, *(p for p in factors if p <= 13)]))
                big = tuple(p for p in factors if p > 13)
                b0 = prod(small)
                cutoff = 18//r
                if b0 >= 25:
                    k = 1
                    for p in small:
                        k *= p
                        if k >= 25:
                            break
                    case = "small prefix"
                elif big and big[0] <= 31:
                    k = big[0]
                    case = "selected prime"
                else:
                    k = None
                    case = "residual"
                if k is None:
                    expanded = prefix(b0//r, cutoff)
                    if expanded and w != prod(big):
                        assert b0 > 18
                else:
                    v = b//k
                    k_free, v_free = k//gcd(k, r), v//gcd(v, r)
                    assert k_free*v_free == w and gcd(k_free, v_free) == 1
                    expanded = sum(mobius(i)*mobius(j) for i in divisors(k_free)
                                   for j in divisors(v_free) if r*i*j <= 18)
                for a in (30, 35):
                    p = b//isqrt(a)+1
                    while not prime(p):
                        p += 1
                    q = p+1
                    while not prime(q):
                        q += 1
                    n = a*p*q
                    for c in (b+1, b+2, b+5):
                        shift = n+c*b
                        if shift % 2 or gcd(b, shift) > 1:
                            continue
                        assert isqrt(shift)//2 < b <= isqrt(shift)
                        weight = prefix(a, 15)*prefix(c, 15)
                        model = weight*prefix(w, cutoff)
                        actual_prime = weight*int(prime(w))
                        actual_composite = weight*expanded*int(not prime(w))
                        assert model == actual_prime+actual_composite
                        counts["integer rows"] += 1
                        if actual_composite:
                            counts[case] += 1
                            counts["negative composite weight"] += actual_composite < 0
                            counts["positive composite weight"] += actual_composite > 0
    assert all(counts[key] for key in ("residual", "selected prime", "small prefix",
                                       "positive composite weight", "negative composite weight"))
    return counts


def check_interior_obstruction():
    factors = (F(".02"), F(".23"), F(".25"), F(1, 16))
    total = sum(factors)
    assert total == F(9, 16)
    for subset in range(1 << len(factors)):
        rho = sum(x for i, x in enumerate(factors) if subset & (1 << i))
        assert not (rho+total < 1 and F(7, 32)+5*total-3*rho < 2)
    for layout in product(range(3), repeat=len(factors)):
        columns = [sum(x for x, slot in zip(factors, layout) if slot == k) for k in range(3)]
        assert not (columns[0]+columns[2] < F(7, 16) and columns[1] < F(7, 32))
    return {"two-column assignments": 16, "three-column assignments": 81}


if __name__ == "__main__":
    for check in (check_crt, check_spectral_coefficients, check_shapes, check_integer_rows,
                  check_interior_obstruction):
        print(dict(check()))
