"""Exact finite tests for 001–005. No floating-point test of an asymptotic."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm, isqrt
from random import Random

counts = Counter()
rng = Random(0x2BD154)


def check(condition, label, *inputs):
    if not condition:
        raise ArithmeticError((label, inputs))
    counts[label] += 1


def divisors(n):
    assert n > 0
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d * d != n:
                yield n // d


@lru_cache(None)
def factors(n):
    assert n > 0
    d, out = 2, []
    while d * d <= n:
        while n % d == 0:
            n //= d
            out.append(d)
        d += 1
    return tuple(out + ([n] if n > 1 else []))


def mu(n):
    f = factors(n)
    return 0 if len(f) != len(set(f)) else (-1) ** len(f)


def prefix(n, R):
    return sum(mu(d) for d in range(1, R + 1) if n % d == 0)


def phi(n):
    result = n
    for p in set(factors(n)):
        result = result // p * (p - 1)
    return result


def vaughan():
    # Linearize all prime logarithms by recording their multiplicities.
    for R in [1, 2, 3, 5, 10, 17, 35]:
        for b in range(1, 2001):
            exp = Counter()
            fb = factors(b)
            if b <= R and len(set(fb)) == 1:
                exp[fb[0]] += 1
            for i in divisors(b):
                m = b // i
                if i <= R:
                    for p in factors(m):
                        exp[p] += mu(i)
                    for j in divisors(m):
                        if j <= R and len(set(factors(j))) == 1:
                            exp[factors(j)[0]] -= mu(i)
                if i > R and len(set(factors(i))) == 1:
                    exp[factors(i)[0]] += sum(mu(j) for j in divisors(m) if j > R)
            want = Counter({fb[0]: 1}) if len(set(fb)) == 1 else Counter()
            check(dict((p, e) for p, e in exp.items() if e) == dict(want),
                  "Vaughan", R, b, exp)


def crt():
    for _ in range(10000):
        b = rng.choice((5, 7, 11, 13, 17, 19))
        e, q = rng.randint(1, b - 1), rng.randint(1, 45)
        k = rng.choice((-1, 1)) * rng.randint(1, 227)
        sig = rng.choice((-1, 1))
        y0 = rng.randint(1, 31)
        d, s = gcd(b*e, q), gcd(e, q)
        length = lcm(b*e, q)
        # Direct counting over the full common period, with no inverses.
        n = sum(1 for y in range(y0, y0 + length)
                if y % (b*e) == 0 and (sig*y + k) % q == 0)
        m = sum(1 for y in range(y0, y0 + length)
                if y % e == 0 and (sig*y + k) % q == 0)
        check(n == int(k % d == 0), "CRT", b, e, q, k, sig)
        check(F(n*b-m, b*length) ==
              F(d*int(k % d == 0)-s*int(k % s == 0), b*e*q),
              "centred density", b, e, q, k)
        if q % b:
            check(b*n == m, "local cancellation", b, e, q, k)
        if k % d != 0:
            continue
        f, w, a = b*e // d, q // d, k // d
        check(gcd(f, w) == 1, "reduced gcd")
        t1 = (a * pow(w, -1, f)) % f
        t2 = (-sig * a * pow(f, -1, w)) % w
        # (3) expresses z first, (4) expresses y first.
        check((q*t1-sig*b*e*t2-k) % length == 0, "both Poisson residues",
              b, e, q, k, sig)
        h = rng.randrange(-29, 30)
        check((F(h*t1, f) - F(sig*h*t2, w) - F(h*k, length)) % 1 == 0,
              "CRT phase", b, e, q, k, sig, h)
    for q, k, r in product(range(1, 64), range(1, 41), (1, 4, 9, 17, 30)):
        lhs = sum(F(mu(e)*gcd(e, q), e) for e in range(1, r+1)
                  if k % gcd(e, q) == 0)
        rhs = sum(mu(d)*sum(F(mu(t), t) for t in range(1, r//d+1) if gcd(t, q) == 1)
                  for d in divisors(gcd(q, k)) if d <= r)
        check(lhs == rhs, "unweighted divisor centre", q, k, r)


def merged_phase():
    for _ in range(20000):
        a, d, w = rng.randint(1, 57), rng.randint(1, 33), rng.randint(1, 150)
        u, v = rng.randint(1, 40), rng.randint(1, 40)
        h, j = rng.randrange(-17, 18), rng.randrange(-17, 18)
        if gcd(w, u*v*d) > 1:
            continue
        lhs = F(a*h*pow(w, -1, u*d), u*d)-F(a*j*pow(w, -1, v*d), v*d)
        rhs = F(a*(h*v-j*u)*pow(w, -1, u*v*d), u*v*d)
        check((lhs-rhs) % 1 == 0, "merged phase", u, v, d, w, h, j)
    for U in (2, 4, 8, 15, 25):
        for H in {1, 2, max(1, U//3), U}:
            hs = [h for h in range(-H, H+1) if h]
            merged, fixed, split = Counter(), Counter(), Counter()
            for u, v, i, j in product(range(U, 2*U), range(U, 2*U), hs, hs):
                y, g = i*v-j*u, gcd(u, v)
                if not y:
                    continue
                merged[u*v, y] += 1
                fixed[u, v, y] += 1
                split[g, y//g] += 1
            for (u, v, y), n in fixed.items():
                g = gcd(u, v)
                check(y % g == 0 and n <= 1+2*H*g//max(u, v),
                      "difference step", u, v, y, n)
            # Verify the complete sequence of majorants in (5).
            tau = max(sum(1 for _ in divisors(s)) for s in range(1, 4*U*U+1))
            tau2 = max(sum(1 for _ in divisors(s)) for s in range(1, 2*U*H+1))
            for K in (1, 2, 5, 11, 2*H*U):
                mass = sum(n*n for (s, y), n in merged.items() if abs(y) <= K)
                sep = sum(n*n for (u, v, y), n in fixed.items() if abs(y) <= K)
                aux = sum(n*(1+2*H*g//U) for (g, t), n in split.items()
                          if abs(g*t) <= K)
                cap = sum((2*K//g)*(2*H)*((2*U-1)//g)*tau2*(1+2*H*g//U)
                          for g in range(1, 2*U))
                check(mass <= tau*sep and sep <= aux <= cap, "low frequency mass",
                      U, H, K, mass, sep, aux, cap)


def moebius_layers():
    for T in (1, 2, 5, 8, 16, 32, 63):
        for _ in range(12):
            intervals, lo = [], T
            while lo <= 2*T:
                hi = min(2*T, lo + rng.randint(0, 1+T//4))
                intervals.append(range(lo, hi+1))
                lo = hi+1
            Y = rng.randint(1, 4*T*T + 10)
            actual = sum(sum(mu(d) for d in J if n % d == 0)**2
                         for n in range(1, Y+1) for J in intervals)
            lhs = sum(F(mu(d)*mu(e), lcm(d, e))
                      for J in intervals for d, e in product(J, J))
            rhs = sum(F(mu(r)**2 * phi(r), r*r) *
                      sum(sum(F(mu(d//r), d//r) for d in J
                              if d % r == 0 and gcd(d//r, r) == 1)**2
                          for J in intervals) for r in range(1, 2*T+1))
            check(lhs == rhs and abs(actual-Y*rhs) <= sum(len(J)**2 for J in intervals),
                  "disjoint Mobius mass", T, Y)

def floor_power(n, r, s):
    target = n**r
    # floor((floor(x^(1/a)))^(1/b)) = floor(x^(1/(ab))).
    # Reduce even exponents by exact square roots before binary search.
    while s % 2 == 0:
        target = isqrt(target)
        s //= 2
    if s == 1:
        return target
    lo, hi = 0, 1 << ((target.bit_length()+s-1)//s)
    while hi-lo > 1:
        mi = (hi+lo)//2
        if mi**s <= target:
            lo = mi
        else:
            hi = mi
    assert lo**s <= target < (lo+1)**s
    return lo


def real_windows():
    # Prove primality of the chosen Mersenne numbers by Lucas-Lehmer.
    def mersenne(exp):
        assert factors(exp) == (exp,)
        p, s = 2**exp-1, 4
        for _ in range(exp-2):
            s = (s*s-2) % p
        check(s == 0, "Mersenne witnesses", exp)
        return p

    v, b = mersenne(61), mersenne(31)
    b2 = 4294967291
    assert factors(b2) == (b2,)
    for t in range(60, 85):
        for j in (-1, 0, 1):
            A = 2**t+j
            r = floor_power(A, 63, 64)
            check((A-2*r > 1) == (r+1 < A-r), "open endpoints", t, j)
            if A == 2**64:
                check(2*r == A, "central empty window")
    nonzero = 0
    for a in range(19, 331):
        n = a*v
        for prime in (b, b2):
            for step in (-2200, -2, 0, 1024):
                c = n//prime+step
                c += (n+c) % 2
                A = n+prime*c
                R, edge = floor_power(A, 1, 16), floor_power(A, 63, 64)
                if not (edge < n < A-edge and R < a <= isqrt(isqrt(A)) and
                        A**111 < prime**256 and prime**2 <= A and A % prime):
                    continue
                check(A % 2 == 0 and v > R and n > 0 and
                      edge < prime*c < A-edge and c**3 > A and c**3 <= A*A and
                      prime**64 <= A**33 and prime > R, "original window", A, a, prime)
                m = prefix(a, R)*prefix(c, R)
                nonzero += int(bool(m))
                check(m == prefix(n, R)*prefix(A-n, R) and
                      prefix(c, R) == sum(mu(e) for e in range(1, R+1)
                                          if (A-n) % (e*prime) == 0),
                      "original factor weights", A, a, prime, R)
    check(nonzero > 100, "nonzero original sample")
    counts["nonzero original rows"] += nonzero


def moving():
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    def diff(x, y):
        return [a-b for a, b in zip(x, y)]

    for m in (1, 2, 3, 4, 5, 12, 17, 31, 32, 33):
        for _ in range(12):
            count = rng.randrange(5, 60)
            z = [0]*count
            f = [z] + [[rng.randrange(-8, 9) for _ in z] for _ in range(m)]
            g = [z] + [[rng.randrange(-6, 7) for _ in z] for _ in range(m)]
            k = m.bit_length()
            R = max(sum(abs(dot(x, y)) for x in g) for y in g)
            score = sum(dot(x, y)**2 for x, y in zip(f, g))
            V = 0
            for ell in range(k):
                d = 2**ell
                changes = [diff(f[min(m, j+d)], f[j]) for j in range(0, m, d)]
                V = max(V, sum(dot(w, w) for w in changes))
                for i in range(1, m+1):
                    a, b = i//d*d, i//(2*d)*(2*d)
                    check(a == b or (b < i and a-b == d), "binary split", i, d)
                for w in changes:
                    check(sum(dot(w, y)**2 for y in g) <= R*dot(w, w),
                          "fixed Gram inequality")
            check(score <= k*k*R*V, "moving Gram inequality", score, k, R, V)


def margins():
    # Include all boundaries and the two branches of the spectral maxima.
    root, top = F(9, 16), F(23, 40)
    low, middle = F(75, 1000), F(15, 100)
    for beta in (root, F(57, 100), F(73, 128), top-F(1, 10**6)):
        eta = (top-beta)/4
        for xi in (0, eta/10):
            for r in (0, eta+xi):
                check(low+F(1, 16)+3*beta/2-1 == -6*eta and
                      root+beta/2-1+r < -eta, "free factor margin")
                for p, q, u, delta in product(
                    (F(111, 256), root), (F(7, 16), root, beta),
                    (low, middle, F(1, 4)), (0, eta)
                ):
                    d, w = p-delta-u, q-delta
                    h, m = r+delta+u+d+w-1, xi+2*u+d-w
                    check(h+u+m-2*(2*u+d) == r+xi+delta-1, "Bessel scale")
                    got = (r+xi+2*h+m-2*d+F(7, 64)+max(0,F(1, 4)-u)+max(0,m-u))
                    bound = -2+3*r+3*xi+F(7, 64)+F(3, 4)+root+beta
                    check(got <= bound <= 2*r-4*eta+4*xi and 2*h-d < r-2*eta,
                          "spectral square budget", beta, p, q, u, delta, r, xi)
                for i, b, e in product((low, middle, F(1,4)),
                                       (F(111,256), F(1,2)), (0, F(1,16))):
                    h = r+b+e+beta-1
                    if i <= middle:
                        check(i+e <= F(1,4) and h-i-e+eta <= r-3*eta,
                              "first grouping")
                    if i >= middle:
                        check(h-i <= r-3*eta, "second grouping")
    check((top-root)/4 == F(1, 320) and
          -2+F(7,64)+F(3,4)+2*root == -F(1,64), "9/16 margin")


if __name__ == "__main__":
    for test in (margins, crt, merged_phase, moebius_layers, vaughan, real_windows, moving):
        test()
    for key, size in sorted(counts.items()):
        print(f"{key} = {size:,}")
