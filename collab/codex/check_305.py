"""Exact arithmetic checks for the free f sum. Analytic estimates stay on paper."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm
from check_296 import run_lean


@lru_cache(None)
def divisors(n):
    return sorted({i for d in range(1, isqrt(n)+1) if n%d == 0 for i in (d, n//d)})


@lru_cache(None)
def mu(n):
    return 1 if n == 1 else -sum(mu(t) for t in divisors(n) if t < n)


@lru_cache(None)
def eig(n, seed):
    if n == 1:
        return 1
    p = divisors(n)[1]
    x = ((p*p + seed*p + 3) % 7) - 3
    return x*eig(n//p, seed) - (eig(n//p//p, seed) if n%(p*p) == 0 else 0)


def hecke():
    cnt = Counter()
    for a, f, k in product(range(1, 39), range(1, 19), range(1, 45)):
        seed = (a+f*jitter(k)) % 7
        def val(n):
            return eig(n, seed)
        total = 0
        for v in divisors(a):
            for v1 in divisors(v):
                v2 = v//v1
                if f%v1 or k%v2 or gcd(f//v1, v2) != 1:
                    continue
                assert v1 == gcd(v, f)
                for d in divisors(gcd(f//v1, k//v2)):
                    r, n = f//v1//d, k//v2//d
                    assert r*n*v*d*d == f*k
                    total += mu(v)*mu(d)*val(a//v)*val(r)*val(n)
                    cnt['splits'] += 1
                    cnt['v1,v2,d>1'] += min(v1, v2, d) > 1 and mu(d)*mu(v) != 0
        assert total == val(a*f*k), (a, f, k)
        cnt['hecke'] += 1
    assert cnt['v1,v2,d>1']
    return cnt


def jitter(k):
    return k*(k+1)//2


def multiples():
    cnt = Counter()
    for s0, h0 in [(11, 3), (23, 7), (41, 9)]:
        primes = [p for p in range(s0, 2*s0) if len(divisors(p)) == 2]
        freq = [h for h in range(-h0, h0+1) if h]
        lines = Counter()
        for s, t in product(primes, repeat=2):
            if s == t:
                continue
            pairs = Counter()
            for h, j in product(freq, repeat=2):
                k = h*t-j*s
                if k <= 0:
                    continue
                assert gcd(k, s*t) == 1
                pairs[k] += 1
                g = gcd(h, j)
                for w in divisors(k):
                    assert k % lcm(g, w) == 0
                    assert gcd(w, g) * lcm(g, w) == g*w
                    lines[h, j, w, 1 << (k.bit_length()-1)] += 1
                    cnt['multiples'] += 1
                    cnt['short'] += k < w*s0 and g > 1 and w > 1
            assert max(pairs.values()) <= 1
        for (h, j, w, K), num in lines.items():
            M, g = max(abs(h), abs(j)), gcd(h, j)
            assert num*w*M <= 4*K*s0*gcd(g, w)
            cnt['lines'] += 1
    assert cnt['short']
    return cnt


def powers():
    cnt = Counter()
    for b, s, q in product([Q(362,1000), Q(3745,10000)], [Q(245,1000), Q(1,4)],
                           [Q(555,1000), Q(9,16)]):
        f, h = b+s-q, b+s+q-1
        assert f >= Q(4,100) and 7*f <= 2*s and f+8*s/25 <= h
        assert 2*b+s <= Q(999,1000)
        a = 2*(h+(f+s)/2-b+Q(1,64)+Q(6,7)*(Q(1,4)-s))
        assert a == -2+b+q+4*s+Q(1,32)+Q(12,7)*(Q(1,4)-s)
        assert a <= -Q(31,1000)
        cnt['vertices'] += 1
        for i, j, k in product(range(11), repeat=3):
            d = f*i/10
            w = d+(h-d)*j/10
            D = (h-w)*k/10
            e = s/4+(D+w)/8-9*h/8
            assert max(e, -D-w)+d+7*D/32 <= 0
            cnt['dual'] += 1
    return cnt


if __name__ == "__main__":
    print(hecke() + multiples() + powers(), flush=True)
    run_lean(305, "FreeQuotient")
