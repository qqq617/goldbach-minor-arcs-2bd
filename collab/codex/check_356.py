"""Finite audits for notes 355–356. No numeric spectral bounds are assumed."""
from collections import Counter
from functools import lru_cache
from math import gcd
from random import Random

from check_296 import run_lean


@lru_cache(maxsize=None)
def divisors(n):
    return tuple(i for i in range(1, n+1) if n % i == 0)


def cusps():
    ans = Counter()
    for g in range(2, 22):
        for B in (g, g*g, g**3):
            for n in range(1, 50):
                if gcd(n, g) != 1:
                    continue
                forms = {(a, b, n//a) for a in divisors(n)
                         for b in range(n//a)}
                for x in range(g):
                    seen = set()
                    for a, b, d in forms:
                        # Decompose M U_x = gamma M' by its first column.
                        A, C = a+b*B*x, d*B*x
                        aa = gcd(A, C)
                        dd = n//aa
                        u, v = A//aa, C//aa
                        # bb from an integral unimodular row reduction
                        if v:
                            r = pow(u, -1, v)
                            s = (1-r*u)//v
                        else:
                            r, s = 1, 0
                        bb = (r*b+s*d) % dd
                        assert (b-u*bb) % dd == (d-v*bb) % dd == 0
                        t, z = (b-u*bb)//dd, (d-v*bb)//dd
                        y = dd*x*pow(aa, -1, g) % g
                        assert u*z-v*t == 1 and (v-z*B*y) % (B*g) == 0
                        assert (a*z-aa) % g == 0
                        seen.add((aa, bb, dd))
                        ans["HNF"] += 1
                    assert seen == forms
                    ans["permutations"] += 1
            for I in range(1, 3*g+1):
                for j in range(1, 2*g+1):
                    if gcd(j, B*I) != 1:
                        continue
                    s = [x for x in range(g) if (B*I-B*j*x) % (B*g) == 0]
                    assert s == [I*pow(j, -1, g) % g]
                    for w in (-g-1, -1, 0, 1, 3):
                        assert (w*j*s[0]-w*I) % g == 0
                        ans["cusp phases"] += 1
                        ans["nonunit I"] += gcd(I, g) > 1
    return ans


def hecke():
    # Formal polynomials in basis chi(k)*lambda(n) in the unramified algebra.
    @lru_cache(maxsize=None)
    def mu(n):
        return -sum(mu(d) for d in divisors(n) if d < n) if n > 1 else 1

    ans = Counter()
    rng = Random(356)
    for _ in range(30000):
        B, u, v, l = (rng.randrange(1, 61) for _ in range(4))
        direct = {h: 1 for h in divisors(gcd(l, B*u*v))}
        by_parts = Counter()
        for e in divisors(gcd(B, u*v)):
            e1 = gcd(e, u)
            e2 = e//e1
            assert v % e2 == 0 and gcd(e2, u//e1) == 1
            for h in divisors(gcd(u//e1, v//e2)):
                u2, v2 = u//(e1*h), v//(e2*h)
                for k in divisors(gcd(v2, l)):
                    Y = v2*l//(k*k)
                    for r in divisors(gcd(Y, u2)):
                        X = Y*u2//(r*r)
                        for s in divisors(gcd(X, B//e)):
                            f = s*r*k*h*e
                            assert (X*(B//e)//(s*s))*f*f == l*u*v*B
                            by_parts[f] += mu(e)*mu(h)
                            ans["product terms"] += 1
        assert dict((k, t) for k, t in by_parts.items() if t) == direct
        ans["Hecke products"] += 1
    return ans


def exponents():
    ans = Counter()
    rng = Random(3560)
    for _ in range(100000):
        b, d, D, a = (rng.randrange(17) for _ in range(4))
        L = rng.randint(max(b, d), b+d)
        U, delta = D+L+a, D+b+d-L
        h = rng.randint(0, min(U, 32))
        v = rng.randint(0, 32-h)
        z = rng.randint(0, 32-h-v)
        M, N, J = 32-delta, 32-a, 32+d-b
        assert U+delta == 2*D+b+d+a and M+N+J <= 96+2*d-h
        m, n, j = (rng.randint(0, t) for t in (M, N, J))
        w = min(16, m, n, j, v)
        cost = 32*(-64-2*d+h-v+2*w+max(0, v-16)+max(0, j+v-64))-25*z
        cost += sum(32*max(0, t-16)+7*(T-t)
                    for t, T in ((m, M), (n, N), (j, J)))
        assert cost <= 0
        ans["long" if j+v > 64 else "short"] += 1
    return ans


if __name__ == "__main__":
    for check in (cusps, hecke, exponents):
        result = check()
        print(dict(result), flush=True)
        assert min(result.values()) > 0
    run_lean(356, "DeterminantSwap")
