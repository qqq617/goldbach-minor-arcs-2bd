"""Finite integer, rational centre and parameter checks for note 261."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod

from check_254 import mobius, phi, prime_factors
from check_256 import divisors
from check_258 import prefix, prime


def small_part(n, y):
    large = n
    for p in prime_factors(n):
        if p <= y:
            while large % p == 0:
                large //= p
    return n//large


def prefix_blocks(b, first, second):
    r = rs = 1
    for p in prime_factors(b):
        if r*p <= first:
            r *= p
        else:
            break
    for p in prime_factors(b):
        if rs >= second:
            break
        rs *= p
    assert rs >= second and rs % r == 0
    return r, rs//r, b//rs


def check_prefix_characterisation():
    checked = 0
    primes = (3, 5, 7, 11, 13, 17, 19)
    for count in range(3, 7):
        for chosen in combinations(primes, count):
            b = prod(chosen)
            for first, second in ((8, 28), (13, 35), (16, 65), (24, 105)):
                # Enumerate possible adjacent nonempty blocks independently.
                for y in (11, 13, 17):
                    if b < second:
                        continue
                    expected = []
                    for end_r in range(1, count-1):
                        for end_s in range(end_r+1, count):
                            r = prod(chosen[:end_r])
                            s = prod(chosen[end_r:end_s])
                            t = prod(chosen[end_s:])
                            if (r <= first < r*chosen[end_r] and
                                r*s//chosen[end_s-1] < second <= r*s and chosen[end_s-1] <= y):
                                expected.append((r, s, t))
                    blocks = prefix_blocks(b, first, second)
                    actual = [blocks] if min(blocks) > 1 and small_part(b, y) >= second else []
                    assert actual == expected
                    checked += 1
    return checked


def check_large_part_placement():
    counts = Counter()
    for size in range(3, 6):
        for small in combinations((3, 5, 7, 11, 13), size):
            for big in (1, 17, 19, 23, 17*19):
                b = big*prod(small)
                for first in (6, 18, 24, 350):
                    second = max(first+1, big*big+1, 160)
                    if prod(small) <= first or b <= second*max(small):
                        continue
                    in_r = big <= first
                    r = big if in_r else 1
                    i = 0
                    while r*small[i] <= first:
                        r *= small[i]
                        i += 1
                    s = 1 if in_r else big
                    j = i
                    assert r*s < second
                    while r*s < second:
                        s *= small[j]
                        j += 1
                    t = prod(small[j:])
                    assert r*s*t == b and b//small_part(b, 13) == big
                    assert r <= first < r*small[i] <= r*max(small)
                    assert r*s//small[j-1] < second <= r*s < second*max(small)
                    # Independently recover admissible label positions from the inequalities.
                    possible = []
                    for left in range(len(small)-1):
                        for middle in range(left+1, len(small)):
                            rr = prod(small[:left])*(big if in_r else 1)
                            ss = prod(small[left:middle])*(1 if in_r else big)
                            if rr <= first < rr*small[left] and rr*ss//small[middle-1] < second <= rr*ss:
                                possible.append((rr, ss, prod(small[middle:])))
                    assert possible == [(r, s, t)]
                    counts["in_R" if in_r else "in_S"] += 1
                    counts["empty_R_small_part"] += i == 0
    assert all(counts[name] for name in ("in_R", "in_S", "empty_R_small_part"))
    return counts


def tag_weight(marks, sigma, allowed):
    count = len(prime_factors(sigma))
    assert all(p in marks for p in prime_factors(sigma))
    return sum((-1)**(count-i)*comb(count, i)*allowed(i) for i in range(count+1))


def check_centres():
    counts = Counter()
    for shift in (420, 462, 1000, 1152):
        for b in (11, 13, 35):
            if gcd(b, shift) != 1:
                continue
            marks = [p for p in (3, 5, 7, 11, 13, 17) if (shift*b) % p]
            for n in range(2, shift, 13):
                for lower, upper in ((0, 0), (1, 2), (2, 3)):
                    def allowed(i):
                        return int(lower <= i <= upper)

                    direct = regrouped = Fraction()
                    true = 0
                    cutoff = 40
                    for sigma in divisors(prod(marks)):
                        weight = tag_weight(marks, sigma, allowed)
                        if not weight:
                            continue
                        for e in range(1, cutoff+1):
                            if not mobius(e):
                                continue
                            q = b*lcm(e, sigma)
                            g = gcd(q, shift)
                            if (shift-n) % q == 0:
                                true += weight*mobius(e)
                            if n % g == 0 and gcd(n//g, q//g) == 1:
                                direct += Fraction(weight*mobius(e), phi(q//g))
                                counts["nonunit"] += g > 1
                        for d in divisors(sigma):
                            for g in divisors(gcd(n, shift)):
                                if not mobius(g) or gcd(n//g, b*sigma) != 1:
                                    continue
                                excluded = sigma*shift*(n//g)
                                for ell in range(1, cutoff//(d*g)+1):
                                    if mobius(ell) and gcd(ell, excluded) == 1:
                                        regrouped += Fraction(weight*mobius(d)*mobius(g)*mobius(ell),
                                                              phi(b*sigma*ell))
                                        counts["shared_with_b"] += gcd(b, ell) > 1
                    raw = 0
                    if (shift-n) % b == 0:
                        c = (shift-n)//b
                        raw = allowed(sum(c % p == 0 for p in marks))*prefix(c, cutoff)
                    assert true == raw and direct == regrouped
                    counts["tests"] += 1
    assert counts["nonunit"] and counts["shared_with_b"]
    return counts


def check_physical_rows():
    counts = Counter()
    for shift in (2**25, 2**26, 7*2**23):
        top = isqrt(shift)
        level = 8*top
        largest = shift//level
        marks = tuple(p for p in (3, 5, 7, 11) if shift % p)
        right = {prod(ps) for ps in combinations((13, 17, 19, 23, 29, 31), 3)}
        right.update(r*t for r in (127, 131, 137, 139, 149) for t in (29, 31, 37, 41, 43, 47, 53))
        for b in sorted(right):
            if not top//2 < b <= top or gcd(b, shift) > 1:
                continue
            right_tags = [p for p in prime_factors(b) if 126 < p <= 149]
            first_family = small_part(b, 23) >= 200
            if not first_family and not right_tags:
                continue
            for a in range(95, 271):
                if gcd(a, b) != 1 or not any(a % p == 0 for p in marks):
                    continue
                lower, upper = shift//(4*a)+1, (3*shift-1)//(4*a)
                start = lower + (shift*pow(a, -1, b)-lower) % b
                for v in range(start, upper+1, b):
                    ps = prime_factors(v)
                    if not mobius(v) or min(ps) <= 11 or max(ps) > largest or prime(v):
                        continue
                    c = (shift-a*v)//b
                    ha = sum(a % p == 0 for p in marks)
                    hc = sum(c % p == 0 for p in marks)
                    if not hc or not 1 < ha+hc < 5 or max(prime_factors(c)) > largest:
                        continue
                    short_choices = [p for p in ps if 251 < p <= 401]
                    if not first_family and not short_choices:
                        continue
                    if first_family:
                        name = "E1"
                        r, s, t = prefix_blocks(b, 31, 200)
                        assert min(r, s, t) > 1 and max(prime_factors(s)) <= 23
                        smooth = small_part(a, 11)
                        short = a//smooth
                        left_a = sum(mobius(i)*mobius(j)
                                     for i in divisors(smooth) for j in divisors(short) if i*j <= 18)
                        left_v = prefix(v, level//a)
                    else:
                        name = "E2"
                        r, = right_tags
                        s, t = 1, b//r
                        left_a = prefix(a, 18)
                        left_v = Fraction()
                        for p in short_choices:
                            rem = v//p
                            multiplicity = 1+sum(251 < q <= 401 for q in prime_factors(rem))
                            left_v += Fraction(prefix(rem, level//a)-prefix(rem, level//(a*p)),
                                               multiplicity)
                        counts["two_left_choices"] += len(short_choices) == 2
                    right_b = sum(mobius(i)*mobius(j)*mobius(k)
                                  for i in divisors(r) for j in divisors(s) for k in divisors(t)
                                  if (shift-a*v)*i*j*k <= level*b)
                    raw = prefix(a, 18)*prefix(c, 18)*prefix(v, level//a)*prefix(b, level//c)
                    assert raw == left_a*prefix(c, 18)*left_v*right_b
                    counts[name] += 1
                    if raw:
                        counts[name+("+" if raw > 0 else "-")] += 1
                    counts["active_right_cut"] += right_b != 1
    for key in ("E1+", "E1-", "E2+", "E2-", "two_left_choices", "active_right_cut"):
        assert counts[key] > 0, (key, counts)
    return counts


def check_complement():
    total = equality = 0
    for h in range(2, 501):
        if not mobius(h):
            continue
        for q, c in ((35, 5), (23, 3), (71, 16), (13, 13), (5, 8)):
            # The large prime is beyond the cutoff, as in (11).
            large = 503
            dual = -mobius(h)*sum(mobius(f) for f in divisors(h) if q*f < c*h)
            assert prefix(large*h, q//c) == dual
            total += 1
            equality += any(q*f == c*h for f in divisors(h))
    assert equality
    return total, equality


def check_exponents():
    frac = Fraction
    theta, w = frac(7, 32), frac(9, 16)
    epsilon = frac(1, 100000)
    for gap in (frac(1, 1000), frac(26, 1000)):
        for s in (frac(57, 160), frac(61, 160)):
            assert gap > epsilon and w+s+2*gap < 1-8*epsilon
            base = 5*w-3*s+gap
            assert theta+base < 2-15*epsilon
            assert 2*theta*(gap+2*s-w)+base < 2-15*epsilon
    for r in (frac(378, 1000), frac(386, 1000)):
        for nu in (frac(394, 1000), frac(402, 1000)):
            q2 = w-r
            assert r < nu-epsilon and 2*nu+q2 < 1-8*epsilon
            assert theta+nu+r+5*q2 < 2-15*epsilon
            assert 2*theta*(nu-q2)+nu+r+5*q2 < 2-15*epsilon
    assert (frac(7, 16)-frac(33, 32)/3)*3/10 == frac(9, 320)
    delta, gap, total = frac(1, 100), frac(1, 1000), frac(402, 1000)
    assert 2*frac(1, 5) < total < frac(7, 16)-delta-2*(delta+gap)
    assert 3*total-delta-gap > frac(33, 32)
    assert w+frac(48, 100) > 1 and 5*frac(48, 100) > 2


if __name__ == "__main__":
    print("Greedy splits:", check_prefix_characterisation())
    print("Larger factor placement:", dict(check_large_part_placement()))
    print("Congruences and rational centres:", dict(check_centres()))
    print("Scaled four-weight rows:", dict(check_physical_rows()))
    print("Large-prime complements, including equal endpoints:", check_complement())
    check_exponents()
    print("Both sets of dispersion margins and the smoothness threshold verified.")
