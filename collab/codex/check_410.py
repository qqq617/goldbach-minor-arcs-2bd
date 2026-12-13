"""Exact checks for 410. Run from the repository root with Python 3.10+."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import gcd

from check_296 import run_lean


def local():
    total = 0
    for p, a in product((2, 3, 5, 7), range(1, 4)):
        m = p**a
        pairs = [(c, d) for c in range(m) for d in range(m) if gcd(c, d, p) == 1]
        assert Q(len(pairs), m*m) == 1-Q(1, p*p)
        stripe = sum(c % p != 0 for c, d in pairs)
        assert Q(stripe, len(pairs)) == Q(p, p+1)
        for s in (1, m-1, 2*m+1):
            n = sum((c-s*d) % m == 0 for c, d in pairs)
            assert Q(n*m, len(pairs)) == Q(p, p+1)
            total += 1
    print("prime-power local densities:", total)


def divisors(n):
    i = 1
    while i*i <= n:
        if n % i == 0:
            yield i
            if i*i != n:
                yield n//i
        i += 1


def hits():
    cap, length = 13, 20
    primes = (13, 17, 19, 23, 29)
    forward, reverse = set(), set()
    zero = negative = cases = tests = 0
    for A, r, (u, v) in product((2, 4, 14, 26, 36, 50, 66, 102), range(1, 7),
                                ((7, 11), (11, 7))):
        if gcd(A, u*v) != 1:
            continue
        allowed = [s for s in primes if A % s]
        for c0, d0 in product(range(1, cap+1), repeat=2):
            c, d = c0*v, d0*u
            if gcd(c, d) != 1:
                continue
            labels = [s for s in allowed if gcd(c, s) == 1 and (c0-s*d0) % r == 0]
            rows = []
            weights = []
            for s in labels:
                value = Q()
                for y in range(1, length+1):
                    l, rem = divmod(d*s*y+A*r, c)
                    if rem == 0:
                        assert (u*y-v*l) % r == 0
                        rows.append((s, y, l))
                        value += Q(c*y, length**2)
                weights.append(value)
            for z in (Q(0), Q(1), Q(5, 11)):
                n = len(weights)
                centered = [x-z for x in weights]
                pair = sum(x*y for i, x in enumerate(weights)
                           for j, y in enumerate(weights) if i != j)
                assert sum(centered)**2 == (sum(x*x for x in centered) + pair
                      - z*z*n*(n-1) - 2*z*(n-1)*sum(centered))
                tests += 1
            for (s, y1, l1), (t, y2, l2) in product(rows, repeat=2):
                if s == t:
                    continue
                k, rem = divmod(s*y1-t*y2, c)
                assert rem == 0 and l1-l2 == k*d
                assert s*y1*l2-t*y2*l1 == A*r*k
                assert gcd(s*y1-t*y2, l1-l2) == abs(k)
                if k > 0:
                    forward.add((A, r, k, u, v, s, t, y1, y2, l1, l2, c0, d0))
                elif k == 0:
                    zero += 1
                else:
                    negative += 1
        # Start from the positive determinant, without consulting the hit lists.
        for s, t in product(allowed, repeat=2):
            if s == t or (s-t) % r:
                continue
            cases += 1
            for y1, y2 in product(range(1, length+1), repeat=2):
                left, right = s*y1, t*y2
                if left <= right:
                    continue
                for k in divisors(left-right):
                    c = (left-right)//k
                    if c % v or c > v*cap or gcd(c, s*t) != 1:
                        continue
                    c0 = c//v
                    for l1 in range(1, (cap*u*left+A*r)//c+1):
                        l2, rem = divmod(A*r*k+right*l1, left)
                        if rem or l2 >= l1 or gcd(left-right, l1-l2) != k:
                            continue
                        d0, rem = divmod(l1-l2, k*u)
                        if rem or d0 > cap or (c0-s*d0) % r:
                            continue
                        reverse.add((A, r, k, u, v, s, t, y1, y2, l1, l2, c0, d0))
    assert forward == reverse and len(reverse) == negative
    shared = sum(gcd(k, r) > 1 for A, r, k, *_ in forward)
    bad = sum(gcd(A, r) > 1 for A, r, *_ in forward)
    assert shared and bad and zero
    print("moments:", tests, "label sets:", cases, "positive pairs:", len(reverse),
          "negative:", negative, "zero:", zero, "gcd(k,r)>1:", shared, "gcd(A,r)>1:", bad)


def scales():
    largest = [-10]*5
    for xyz, p, e, b in product(combinations_with_replacement((22999, 23001), 3),
                                (49999, 50000), (6249, 6250), (0, 600)):
        x, y, z, p, e, b = (Q(i, 100000) for i in (*xyz, p, e, b))
        w = 1-x-y-z
        r, f = e-b, x+w-p-b
        h = 2*(p+e)+f-1
        costs = (f-r, f+h-x, f+h-w+Q(1, 4)-x/2-r/2,
                 2*f+2*h-w-r-x+Q(1, 4)+f/4-x/2,
                 p+e+f+3*x/2-1+max(0, Q(1, 4)+f/4-x))
        largest = list(map(max, largest, costs))
        assert 10*x < 27*h and x/4 < h and h < x
    assert all(c <= Q(v, 1000000) for c, v in
               zip(largest, (-501, -24930, -1225, -47001, -22001)))
    print("costs:", [float(x) for x in largest])


def finite():
    local()
    hits()
    scales()


if __name__ == "__main__":
    finite()
    run_lean(410, "PositiveDeterminant")
