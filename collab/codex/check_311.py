"""Compare exact coefficients on small windows with freely chosen integer cutoffs."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt


@lru_cache(None)
def divisors(n):
    if not n:
        return ()
    small = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return tuple(small + [n//d for d in small[::-1] if d*d != n])


def prime(n):
    return len(divisors(n)) == 2


@lru_cache(None)
def mu(n):
    if n == 1:
        return 1
    return -sum(mu(d) for d in divisors(n) if d < n)


def check(A, h, U, X, Y, lower):
    def marks(w):
        return [p for p in divisors(w) if prime(p) and lower < p <= Y]

    def take(v):
        return U < v and prime(v) and A % v != 0

    src, dst, tall, expanded = (Counter() for _ in range(4))
    hits = Counter()
    for n in range(h+1, A-h):
        for a in divisors(n):
            v = n//a
            if not (U < a <= X and U < v):
                continue
            if prime(a) and Y < a and prime(v) and gcd(n, A) == 1:
                tall[n, a, v] += 1
            if not take(v):
                continue
            for p in marks(a):
                if A % p == 0:
                    hits['excluded'] += 1
                    continue
                w = a//p
                z = sum(mu(i) for i in divisors(w) if i <= U < p*i)
                src[n, p, v] += Fraction(z, 1+len(marks(w)))
                hits['repeated'] += (w % p == 0)
                hits['multiple'] += (len(marks(a)) > 1)
                hits['closed'] += (p*w == X)
                hits['open'] += (U % p == 0 and w % (U//p) == 0)
                hits['shared-in-denom'] += any(A % t == 0 for t in marks(w))

    short = [p for p in range(1, A+1) if prime(p) and A % p and lower < p <= Y]
    long = [p for p in range(1, A+1) if prime(p) and A % p and Y < p and U < p <= X]
    for m in range(1, A+1):
        if take(m):
            for p in long:
                if h < p*m < A-h:
                    expanded[p*m, p, m] += 1
        for w in divisors(m):
            v = m//w
            if not take(v):
                continue
            for i in divisors(w):
                if i > U:
                    continue
                hi = X//w
                lo = min(hi, U//i)
                hits['empty'] += hi == lo
                for p in short:
                    if not h < p*m < A-h:
                        continue
                    delta = (p <= hi)-(p <= lo)
                    dst[p*m, p, v] += Fraction(delta*mu(i), 1+len(marks(w)))
    assert tall == expanded and src == dst
    hits['prime'] = sum(tall.values())
    hits['cofactor'] = sum(x != 0 for x in src.values())
    return hits


def main():
    cases = [(a, h, u, x, y, z) for a in (119, 162, 205, 257, 340, 429)
             for h in (0, 3, a//6) for u, x, y, z in
             ((2, 18, 7, 1), (6, 30, 13, 1), (5, 20, 5, 2),
              (7, 48, 11, 3), (8, 6, 7, 1), (4, 18, 2, 3))]
    counts = sum((check(*case) for case in cases), Counter())
    assert all(counts[k] > 0 for k in ('prime', 'cofactor', 'excluded', 'repeated',
               'multiple', 'empty', 'open', 'closed', 'shared-in-denom'))
    print(len(cases), dict(counts))


if __name__ == '__main__':
    main()
