"""Finite checks for note 270. These do not test the analytic asymptotic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, lcm, prod

from check_254 import mobius, phi, prime_factors
from check_256 import divisors, rough
from check_258 import prefix


def check_expansion():
    # m = A-av. Keep the individual b and e tags and allow gcd(b,e)>1.
    labels = common = negative = 0
    bound, z, cutoff = 6000, 3, 7
    direct, split = Counter(), Counter()
    for b in range(51, 160):
        for e in range(2, 16):
            if rough(b, z):
                for m in range(b*e, bound+1, b*e):
                    direct[m, b, e] = mobius(e)*prefix(b, cutoff)
    for d in range(1, cutoff+1):
        for sigma in divisors(6):
            s = lcm(d, sigma)
            for e in range(2, 16):
                l = e*s
                for k in range(1, 160//s+1):
                    if not 51 <= s*k < 160:
                        continue
                    for m in range(l*k, bound+1, l*k):
                        split[m, s*k, e] += mobius(e)*mobius(d)*mobius(sigma)
    assert all(direct[key] == split[key] for key in set(direct) | set(split))
    for (_, b, e), weight in direct.items():
        if weight:
            labels += 1
            common += gcd(b, e) > 1
            negative += weight < 0
    assert common and negative
    return labels, common, negative


def check_period():
    # j=l*delta can share prime factors with either u. Enumerate a full period.
    count = overlap = crt = 0
    for l, k1, k2 in product(range(1, 6), range(1, 9), range(1, 9)):
        delta = gcd(k1, k2)
        j, u, v = l*delta, k1//delta, k2//delta
        period = lcm(l*k1, l*k2)
        assert period == j*u*v
        A = 1+13*period
        for a, b in product((5, 7, 11, 13, 17), repeat=2):
            if gcd(a*b, A) > 1 or gcd(a, j*u) > 1 or gcd(b, j*v) > 1:
                continue
            x, y = phi(j*u), phi(j*v)
            total = 0
            for m in range(period):
                left = (m*a-A) % (j*u) == 0
                right = (m*b-A) % (j*v) == 0
                total += (x*left - (gcd(m*a, j*u) == 1)) * (
                    y*right - (gcd(m*b, j*v) == 1))
                if left and right and a != b:
                    assert (a-b) % j == 0
                    f = (a-b)//j
                    phase = Q(A, a*period) + Q(A*f*pow(b*u, -1, a*v), a*v)
                    assert (Q(m, period)-phase).denominator == 1
                    crt += 1
            assert Q(total, x*y) == ((a-b) % j == 0)-Q(1, phi(j))
            count += 1
            overlap += gcd(j, u*v) > 1
    # During inclusion-exclusion the u_i need no longer be units mod A.
    nonunit = 0
    for j, u, v in product((1, 2, 3, 4), range(1, 10), range(1, 10)):
        a, b = 23, 11
        if gcd(u, v) != 1 or gcd(j, u*v) != 1 or u*v == 1:
            continue
        A, period = 5*u*v, j*u*v
        f = (a-b)//j
        m = ((A + j*u*((A*f*pow(b*u, -1, a*v)) % (a*v))) // a) % period
        assert (m*a-A) % (j*u) == (m*b-A) % (j*v) == 0
        assert m % (u*v) == 0
        nonunit += 1
    assert crt and overlap and nonunit
    return count, overlap, crt, nonunit


def check_center():
    count = shared = 0
    for b, t, e in product(range(2, 65), (2, 21, 50, 315), range(1, 56)):
        if gcd(t, e) > 1 or not mobius(e):
            continue
        factors = prime_factors(e)
        assert Q(phi(b), phi(b*e)) == prod(Q(1, p-1+(b % p == 0)) for p in factors)
        count += 1
        shared += gcd(b, e) > 1
    return count, shared


def check_frequencies():
    # Check uniqueness after choosing f and the bound by the available y slots.
    total = collisions = 0
    N, P, H = 100, 6, 12
    for delta in (1, 2, 3):
        table, seen = Counter(), set()
        for l, a, b in product(range(P+1, 2*P+1), range(N+1, 2*N+1), range(N+1, 2*N+1)):
            if a == b or (a-b) % (l*delta):
                continue
            f = (a-b)//(l*delta)
            for h in range(1, H+1):
                y = abs(f*h)
                assert (y, a, b, f) not in seen
                seen.add((y, a, b, f))
                table[y, a, b] += 1
                total += 1
        Y = H*N//P
        for lam in (1, 2, 3, 5, 6, 16, 24, 25, 48, 201):
            sq = sum(n*n for (y, a, b), n in table.items() if y % lam == 0)
            # Two orders of a,b. f is a signed divisor of y.
            assert sq <= 2*N*P*sum(len(divisors(y))**2 for y in range(lam, Y+1, lam))
        collisions += sum(n > 1 for n in table.values())
    assert collisions
    return total, collisions

def subsets(seq):
    for i in range(len(seq)+1):
        yield from combinations(seq, i)


def check_selection():
    # Small integer model of the prime threshold and the two intervals.
    small, large = (2, 3, 5, 7), (11, 13, 17, 19, 23, 29)
    bands = ((15, 105), (125, 900))
    count = with_prefix = good = 0
    for ss, tt in product(subsets(small), subsets(large)):
        S, b = prod(ss), prod(ss+tt)
        choices = [(u, w, E) for u, w in bands for E in subsets(tt)
                   if prod(E) <= w and prod(E)*S >= u]
        actual = any(u <= d <= w for d in divisors(b) for u, w in bands)
        assert choices or not actual
        if not choices:
            continue
        u, w, E = choices[0]
        R = prod(E)
        candidates = []
        for k in divisors(b):
            if tuple(p for p in prime_factors(k) if p > 7) != E:
                continue
            inside = tuple(p for p in ss if k % p == 0)
            outside = tuple(p for p in ss if k % p)
            if inside and outside and max(inside) >= min(outside):
                continue
            if not inside and R < u:
                continue
            if inside and not (k//max(inside) < u <= k):
                continue
            candidates.append(k)
        assert len(candidates) == 1
        k = candidates[0]
        assert u <= k <= w
        for F in (1, 19, 65):
            assert prefix(b, F) == sum(mobius(i)*mobius(j)
                                       for i in divisors(k) for j in divisors(b//k)
                                       if i*j <= F)
        count += 1
        good += actual
        with_prefix += k != R
    assert with_prefix
    return count, good, with_prefix


def check_corners():
    theta = Q(7, 32)
    worst = -1
    for a, b, e, s in product((199, 201), (479, 481), (59, 61), (0, 115)):
        a, b, e, s = (Q(t, 1000) for t in (a, b, e, s))
        p, k, m = e+s, b-s, 1-a
        H = p+2*k-m
        Y = H+a-p
        assert H > Q(1, 10) and Y <= 2*a and p < a
        assert 1+Y+2*a == 2*k+4*a
        ratio = 2*(m-p-2*k)+theta+2*k+4*a+2*a+H-2*(m+2*a-p)
        assert ratio == theta-1+3*a+p
        worst = max(worst, ratio)
    assert worst == -Q(9, 4000)
    count = 0
    for n, b, e, k in product((399, 401), (479, 481), (59, 61), (84, 135, 144, 197)):
        q1, q2 = (b-k, k+e) if k <= 135 else (b-k+e, k)
        assert q1 < n and 2*n+q2 <= 999
        assert 2*theta*Q(n-q2, 1000) <= theta
        assert theta+Q(n+q1+5*q2, 1000) <= Q(7799, 4000)
        count += 1
    for t, u in product(range(229, 232), range(249, 252)):
        if 479 <= t+u <= 481:
            assert min(t, u)+2*399 >= 1027 and t+u > 401
    return str(worst), count


if __name__ == "__main__":
    print("Signed tags, shared primes, negative weights:", *check_expansion())
    print("Periods, overlap, phases, nonunit phases:", *check_period())
    print("Euler terms, shared factors:", *check_center())
    print("Frequency labels, repeated positions:", *check_frequencies())
    print("Selections, actual divisors, nonempty prefixes:", *check_selection())
    print("Worst exponent, grouping corners:", *check_corners())
