"""Local checks for note 314. Use integers and fractions, never a spectral oracle."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd, lcm
from check_296 import run_lean


@lru_cache(None)
def phi(q):
    return sum(gcd(q, i) == 1 for i in range(q))


def check_periods():
    counts = Counter()
    for q1, q2 in product(range(1, 26), repeat=2):
        d, period, a, b = gcd(q1, q2), lcm(q1, q2), phi(q1), phi(q2)
        assert phi(period) * phi(d) == a * b
        for x in (1, 11, 30, 43):
            if gcd(x, period) > 1:
                continue
            for p, q in product((2, 3, 5, 7, 13), repeat=2):
                valid = gcd(p, q1) == gcd(q, q2) == 1
                comp = (p-q) % d == 0
                total = 0
                sols = []
                for m in range(period):
                    ok1, ok2 = (p*m-x) % q1 == 0, (q*m-x) % q2 == 0
                    total += (a*ok1 - (gcd(p*m, q1) == 1)) * (b*ok2 - (gcd(q*m, q2) == 1))
                    if ok1 and ok2:
                        sols.append(m)
                assert total*phi(d) == valid*a*b*(comp*phi(d)-1)
                assert len(sols) == int(valid and comp)
                counts['periods'] += 1
                counts['nonunits'] += not valid
                counts['incompatible'] += valid and not comp
                if sols and p != q:
                    u, v = q1//d, q2//d
                    f = (p-q)//d
                    assert gcd(q*u, p*v) == 1
                    z = x*f*pow(q*u, -1, p*v)
                    assert (x+d*u*z) % p == 0
                    m0 = (x+d*u*z)//p
                    assert m0 % period == sols[0]
                    first = Fraction(x, p*period) + Fraction(z, p*v)
                    assert first == Fraction(m0, period)
                    counts['phases'] += 1
                    counts['negative difference'] += f < 0
                    counts['noncoprime shared part'] += gcd(d, u*v) > 1
    return counts


def check_merge():
    counts = Counter()
    for r1, r2, s1, s2 in product((2, 3, 6, 9), (2, 4, 6, 9), (5, 7, 25), (5, 7, 35)):
        r, s = r1*r2, s1*s2
        for k, t in product(range(1, 9), repeat=2):
            if gcd(r*k, s*t) != 1:
                continue
            for z1, z2 in product((-3, -1, 1, 3), (1, 2, -3)):
                y = z1*r2*s2-z2*r1*s1
                val = (Fraction(z1*pow(r1*k, -1, s1*t), s1*t)
                       - Fraction(z2*pow(r2*k, -1, s2*t), s2*t))
                merged = Fraction(y*pow(r*k, -1, s*t), s*t)
                assert (val-merged).denominator == 1
                counts['merged'] += 1
                counts['same-color overlap'] += gcd(r1, r2)*gcd(s1, s2) > 1
                counts['zero difference'] += not y
    return counts


def check_diag():
    counts = Counter()
    for v1, v2 in product(range(1, 29), repeat=2):
        for a1, a2 in product((1, -3, 5), (-1, 2, 7)):
            if gcd(a1, v1) > 1 or gcd(a2, v2) > 1:
                continue
            bound = 21
            n = 0
            for h1 in range(-bound, bound+1):
                if h1 == 0 or (a1*h1*v2) % (a2*v1):
                    continue
                h2 = a1*h1*v2//(a2*v1)
                if abs(h2) > bound:
                    continue
                assert h1 % (v1//gcd(v1, v2)) == h2 % (v2//gcd(v1, v2)) == 0
                n += 1
            assert n*max(v1, v2) <= 2*bound*gcd(v1, v2)
            counts['reduced denominator pairs'] += 1
            counts['nonzero pairs'] += n
    return counts


def check_cusp():
    counts = Counter()
    for r, s in product(range(1, 18), repeat=2):
        if gcd(r, s) > 1:
            continue
        k = pow(s, -1, r)
        d = (1-s*k)//r
        q = r*s
        W = ((r, -k), (q, r*d))
        inv = ((r*d, k), (-q, r))

        def mat(A, B):
            return tuple(tuple(sum(A[i][j]*B[j][l] for j in (0, 1))
                               for l in (0, 1)) for i in (0, 1))

        assert mat(W, inv) == ((r, 0), (0, r))
        for a, b, t, h in product(range(-2, 3), repeat=4):
            det = a*h-b*t*q
            if det <= 0 or gcd(q, det) != 1:
                continue
            D = ((a, b), (q*t, h))
            T = mat(mat(inv, D), W)
            assert all(v % r == 0 for row in T for v in row)
            assert T[1][0] == r*q*(-a-s*b+r*t+h)
            assert T[0][0]*T[1][1]-T[0][1]*T[1][0] == r*r*det
            counts['cusp matrices'] += 1
    return counts


def check_314():
    for check in (check_periods, check_merge, check_diag, check_cusp):
        counts = check()
        assert min(counts.values()) > 0
        print(dict(counts), flush=True)


if __name__ == "__main__":
    check_314()
    run_lean(314, "UniformShort")
