"""Shift-prime recursion from note 279 with exact weighted counts and means."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from functools import lru_cache


def valuation(A, p):
    v = 0
    while A % p == 0:
        A //= p
        v += 1
    return v


def expand(p, v):
    # sign, exponents removed from the two columns, forbidden final column
    yield 1, 0, 0, 0
    for first in (1, 2):
        for k in range(1, v+1):
            l = (k+int(first == 1))//2
            last = first if k % 2 == 1 else 3-first
            yield (-1)**k, l, k-l, (3-last if k == v else 0)


def terms(A):
    ps = [p for p in (2, 3, 5, 7) if A % p == 0]
    vs = [valuation(A, p) for p in ps]
    assert prod(p**v for p, v in zip(ps, vs)) == A
    for tup in product(*(list(expand(p, v)) for p, v in zip(ps, vs))):
        sign = prod(x[0] for x in tup)
        u = prod(p**x[1] for p, x in zip(ps, tup))
        v = prod(p**x[2] for p, x in zip(ps, tup))
        r = prod(p for p, x in zip(ps, tup) if x[3] == 1)
        s = prod(p for p, x in zip(ps, tup) if x[3] == 2)
        assert A % (u*v) == 0
        assert gcd(A//(u*v), r*s) == 1 and gcd(r, s) == 1
        assert u*v % (r*s) == 0
        yield sign, u, v, r, s


def recurrences():
    total = crossed = multi = labels = 0
    for A, j in product((2, 4, 6, 8, 12, 24, 30, 36, 48, 60, 72, 120,
                          144, 180, 216, 432, 720, 840, 900), (1, 5, 7)):
        if gcd(A, j) != 1:
            continue
        # a and b are prime to A*j and coincide mod j.
        a, b = 11, 11+12*j
        while gcd(b, A) != 1:
            b += j
        M = 193
        K1, K2 = 23, 25
        @lru_cache(None)
        def core(u, v, r, s):
            shift = A//(u*v)
            count, mean = 0, Q(0)
            for i, k in product(range(1, K1//u+1), range(1, K2//v+1)):
                if gcd(b*i, a*k) > 1 or gcd(i, r) > 1 or gcd(k, s) > 1:
                    continue
                weight = (u*i % 9-4)*(v*k % 13-5)
                # Use a non-constant weight evaluated on the original m.
                for m in range(1, M//(u*v)+1):
                    if (a*m-shift) % (j*i) == (b*m-shift) % (j*k) == 0:
                        count += weight*((u*v*m)**2 % 19-9)
                mean += Q(M*weight, u*v*j*i*k)
            return count, mean
        lhs = core(1, 1, A, A)
        count, mean = 0, Q(0)
        for sign, u, v, r, s in terms(A):
            c, m = core(u, v, r, s)
            count += sign*c
            mean += sign*m
            labels += 1
            crossed += gcd(u, v) > 1 and c != 0
            multi += r*s > 1 and c != 0
        assert lhs == (count, mean), (A, j, lhs, count, mean)
        total += 1
    assert crossed and multi
    return total, labels, crossed, multi


def scales():
    count = 0
    worst = [Q(-1)]*3
    for n, p, k in product((199, 201), (59, 196), (344, 481)):
        n, p, k = (Q(y, 1000) for y in (n, p, k))
        m = 1-n
        h = p+2*k-m
        bound = Q(7, 64)+max(Q(0), Q(1, 4)-n)+2*n+h-2*k
        assert bound == -1+Q(7, 64)+Q(1, 4)+2*n+p
        worst = list(map(max, worst, (bound, p-n, h+n-p-2*n)))
        count += 1
    assert worst == [-Q(341, 8000), -Q(3, 1000), -Q(38, 1000)]
    return count, *(str(w) for w in worst)


if __name__ == "__main__":
    print("shift recursion", recurrences())
    print("bounds", scales())
