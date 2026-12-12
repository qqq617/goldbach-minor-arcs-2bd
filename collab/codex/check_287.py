"""Note 287. Shift removal, frequency axes, shared twists, divisor counts and costs."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd

from check_254 import close, mobius, root
from check_256 import divisors
from check_285 import lam


def frequencies():
    totals = pairs = shifted = axes = 0
    for s, t in combinations((11, 13, 17, 19, 23, 29), 2):
        H = 4
        by_k = defaultdict(list)
        for h, j in product(range(-H, H+1), repeat=2):
            k = h*t-j*s
            if k:
                by_k[k].append((h, j))
        assert all(len(ls) == 1 for ls in by_k.values())
        totals += len(by_k)
        for f in divisors(t-s):
            A, q = 210, s*t
            B = A*f
            assert gcd(B, q) == 1
            for D in (1, t):
                C = q//D

                def coeff(n):
                    return lam(C, n//D) if n % D == 0 else 0

                for k, ((h, j),) in by_k.items():
                    k = abs(k)
                    assert coeff(B*k) == sum(mobius(v)*lam(C, B//v)*coeff(k//v)
                                             for v in divisors(gcd(B, k)))
                    shifted += 1
                    axes += h*j == 0
                    if h*j == 0:
                        assert gcd(B, k) == gcd(B, abs(h+j))
                for v in divisors(B):
                    if v > 9:
                        continue
                    for r in range(1, s):
                        # The second prime vanishes after the Atkin-Lehner inversion.
                        for sign in (-1, 1):
                            x = sign*r*v*pow(t, -1, s)
                            assert (pow(x*t, -1, s)-sign*pow(v*r, -1, s)) % s == 0
                            pairs += 1
    return totals, shifted, axes, pairs


def additive():
    count = 0
    for s, t, v, sign in product((11, 13), (17, 19), (1, 3, 10), (-1, 1)):
        H = 4
        for n in range(1, 18):
            k = sign*v*n
            # This finite s-point transform checks the congruence before Poisson.
            src = 0
            split = 0j
            for h in range(-H, H+1):
                a = t*h-k
                value = (h*h+2)*(1+3*a**2) if abs(a) <= s*H else 0
                if a % s == 0:
                    src += value
                split += sum(value*root(s, r*(k*pow(t, -1, s)-h) % s) for r in range(s))/s
            close(src, split)
            count += 1
    return count


def changing_f():
    checks = overlap = cases = 0
    for A, G, H, DK in product((12, 30, 66, 210, 504), (2, 4, 8, 16),
                                (20, 50, 128), (1, 2, 4, 8)):
        images = Counter()
        for f in range(G, 2*G):
            for v in divisors(A*f):
                if v*DK > H:
                    continue
                v1 = gcd(v, A)
                v2 = v//v1
                assert f % v2 == 0 and A % v1 == 0
                assert v2 <= min(2*G-1, H//DK)
                images[v] += 1
                overlap += gcd(v1, v2) > 1
                checks += 1
        bound = min(2*G-1, H//DK)
        assert len(images) <= len(divisors(A))*bound
        assert sum(Q(1, v*DK) for v in images) <= (
            sum(Q(1, j) for j in divisors(A))*sum(Q(1, j*DK) for j in range(1, bound+1)))
        cases += 1
    assert overlap
    return cases, checks, overlap


def costs():
    count = 0
    for s, r0, b0, u0, g0 in product((Q(233, 1000), Q(267, 1000)),
                                      range(10, 19), range(11), range(13), range(1, 9)):
        r = r0*s/30
        h = s-r
        beta, g = h*b0/10, s*g0/25
        M = s+r+beta
        T = u0*M/12
        twice = Q(7, 32)
        short = s-2*M+s+r+twice*(M-T)
        long = s-2*M+T+r+twice*(M-T)
        assert short <= -beta and long <= -beta
        assert long+s/4+T-2*s <= s/4-h
        assert twice*beta+min(g, h-beta) <= (1-twice)*g+twice*h
        assert twice*(s+h) <= h
        count += 1
    return count


if __name__ == "__main__":
    print("differences, shifted coefficients, axes, common twists", frequencies())
    print("finite additive transforms", additive())
    print("ranges, divisor labels, shared primes", changing_f())
    print("spectral scale tests", costs())
