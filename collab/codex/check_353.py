"""Integer, rational and Lean checks of notes 352 and 353. No spectral claim."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, lcm

from check_296 import run_lean
from check_340 import split_partial
from check_344 import divisors


def spacing():
    ans = Counter()
    for v, s, levelpart in product((1, 2, 6, 15, 35), (11, 13), (9, 16, 45, 100, 147)):
        l = levelpart
        assert gcd(s, v) == 1
        c = 1
        for p in (2, 3, 5, 7):
            if v % p == 0 and l % (p*p) == 0:
                c *= p*p
        for C in divisors(l*s)[::2]:
            rows = []
            for r, D in product(range(9, 19), (1, 2, 6, 9, 15, 25)):
                if gcd(r, s) > 1:
                    continue
                k = v*r//gcd(v*r, D)
                w = split_partial(C, k)
                k0 = k//w
                assert v*r % k0 == 0 and gcd(v, w)**2 <= c
                rows.append((r, D, k0, gcd(v, w)))
            for i, (r, D, k, bw) in enumerate(rows):
                for t, F, h, bh in rows[i+1:]:
                    assert c % (bw*bh) == 0
                    assert v*lcm(r, t) % lcm(k, h) == 0
                    assert v*r*t % lcm(k, h) == 0
                    ans["pairs"] += 1
                    ans["different D"] += D != F
                    ans["shared v in both"] += k*h > v*r*t
                    ans["nontrivial weight"] += bw*bh > 1
    return ans


def signed_dual():
    ans = Counter()
    for s, t, a in [(35, 33, 1), (35, 33, 13), (65, 77, 3), (105, 143, 17)]:
        level = s*t*a
        for v in (1, 2, 3, 5, 11, 17):
            if gcd(v, level) > 1:
                continue
            for j in range(1-s, s):
                d = gcd(s, j)
                p = s//d
                W = level//p
                assert gcd(p, W) == 1
                x = (j//d)*v*pow(t, -1, p) % p
                assert gcd(x, p) == 1
                y = pow(x*W, -1, p)
                assert y == pow(a*v*d*(j//d), -1, p)
                ans["phases"] += 1
                ans["proper divisor"] += 1 < d < s
                ans["zero"] += j == 0
                for n in (-13, -2, -1, 1, 2, 13):
                    assert (j*v*pow(t, -1, s)*n-d*x*n) % s == 0
                    assert (n-y*W*x*n) % p == 0
                    ans["signed congruences"] += 1
        for D in divisors(level):
            for v in (1, 2, 19):
                if gcd(v, level) > 1:
                    continue
                for j in range(1, 32):
                    for step in (s, t):
                        d = gcd(D, step)
                        assert (step*j % (v*D) == 0) == (j % (v*D//d) == 0)
                        if step*j % (v*D) == 0:
                            assert step*j//(v*D) == (step//d)*(j//(v*D//d))
                            ans["axis terms"] += 2
    return ans


@lru_cache(None)
def coeff(C, n):
    """Formal Hecke coefficients with invented prime values and bad primes C."""
    if n == 1:
        return 1
    p = divisors(n)[1]
    m = n//p
    return (p % 5-2)*coeff(C, m)-(coeff(C, m//p) if m % p == 0 and C % p else 0)


def mob(n):
    if n == 1:
        return 1
    p = divisors(n)[1]
    return 0 if n % (p*p) == 0 else -mob(n//p)


def axis():
    ans = Counter()
    for C, c, m in product((1, 6, 15, 35, 99), range(1, 62), range(1, 82)):
        terms = [mob(k)*coeff(C, c//k)*coeff(C, m//k)
                 for k in divisors(gcd(c, m)) if gcd(k, C) == 1]
        assert sum(terms) == coeff(C, c*m)
        ans["Hecke inversions"] += 1
        ans["bad primes"] += gcd(C, gcd(c, m)) > 1
    return ans


def scales():
    ans = Counter()
    th = Q(7, 64)
    for x, n, q, r in product(range(13940, 15011, 61), range(52800, 56301, 241),
                               range(54950, 56251, 100), (5150, 5400, 5580, 5625, 5900, 6250)):
        x, n, q, r = (Q(v, 100000) for v in (x, n, q, r))
        if not (2*x+Q(".2495") <= n <= min(1-3*x, q+Q(".00021"))
                and Q("1.5993") <= Q("2.6")*(n-2*x)+2*q-3*r):
            continue
        s = x+2*r
        f = n-q+r
        h = f+2*q-1
        if f < Q(".0303"):
            continue
        E = q+f/2+3*s/2-1
        B = E+max(0, Q(".25")-s)
        C = B+f/4
        r0 = s-h
        full = C+max(0, r0-2*s/7)/2
        ans["boxes"] += 1
        if r <= Q(".05625"):
            assert full <= Q("-.00019")
            ans["window"] += 1
        elif full <= Q("-.0001"):
            ans["extra"] += 1
        else:
            ans["open"] += 1
        for a in (0, r):
            base = E-3*a/2+max(0, Q(".25")-s+a/2)
            P = (2*f+r)/4 if a else f/4
            for d in (0, r):
                costs = [
                    base+(f-h)/2+th*(h+s-a),
                    base+P+(s-a-2*h)/4,
                    base-(r0-a)/2,
                    base+(f+2*a-s)/2,
                    base-(r0+d)/2+th*(s+r0-a-d),
                    base-(r0+d)/2+(f-d)/2+th*r0,
                ]
                if a or d:
                    costs += [base+P-d/2, base+P+r0/2-a/4-d]
                assert max(costs) <= Q("-.00074")
                ans["auxiliary costs"] += len(costs)
    return ans


if __name__ == "__main__":
    for check in (spacing, signed_dual, axis, scales):
        result = check()
        print(dict(result), flush=True)
        assert min(result.values()) > 0
    run_lean(353, "TwoRight", "CommonDenominator", "SignedRight")
