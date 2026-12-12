"""Exact endpoint and divisor checks for 319. Prime slots may repeat."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb
from check_296 import run_lean


def check_scales():
    # Units 10^-5, then multiply by 30 so every cap below is integral.
    Z = 3000000
    counts = Counter()
    for q0 in range(54950, 56251, 5):
        for w0 in range((q0+1)//2-6260, 27119, 10):
            q, w = 30*q0, 30*w0
            fmax = min((Z+w-2*q)//3, Z-q-3*w//2, (3*Z-4*q-2*w)//5)-300
            assert fmax >= 3063*30
            for f in (300, fmax):
                h = 2*q+f-Z
                assert 9900*30 <= h <= 17400*30 and f <= 5800*30
                assert f+h <= w-40*30 and 2*h-q <= -Z//5
                assert 2*f+h-w <= -900
                assert 3*(q+f) <= 186000*30
                # Evaluate the positive parts without truncating fractions.
                hi = 4*(q+f-Z)+6*w+max(0, Z+f-4*w)
                assert hi*134+4*max(0, 10*w-27*h+10*max(0,w-4*h)) <= -1200*134
                assert 64*(q+2*f-Z)+32*(w+h)+7*Z <= -64*300
                counts['frequency endpoints'] += 1
    return counts


def divisors(x):
    if not x:
        yield ()
        return
    for d in divisors(x[1:]):
        for i in range(x[0]+1):
            yield (i, *d)


def diff(n, d):
    return tuple(x-y for x,y in zip(n, d))


def mu_k(v, k):
    # Coefficients of (1-X)^k for powers of a single prime.
    m = 1
    for i in v:
        m *= (-1)**i*comb(k, i)
    return m


def check_divisors():
    # An integer represented by the ordered list of valuations at distinct
    # primes. Equal real sizes can still represent distinct prime slots.
    sz = (1, 13, 40, 76, 620, 1728, 2870, 3050, 3051, 3070, 3120, 3125,
          3126, 3140, 3170, 3200, 3300, 4300, 5950, 6110, 6250)
    N = len(sz)
    counts = Counter()
    for length in range(1, 6):
        for indexes in combinations_with_replacement(range(N), length):
            eta = sum(sz[i] for i in indexes)
            if eta > 6250 or eta < 3044:
                continue
            freq = Counter(indexes)
            n = tuple(freq.values())
            primes = tuple(sz[i] for i in freq)
            def degree(v):
                return sum(a*b for a,b in zip(v, primes))
            ds = [(d,degree(d),mu_k(d,2)) for d in divisors(n)]
            assert sum(y for _,_,y in ds) == mu_k(n,1)
            options = []
            for B in (1, 12, 40, 72, 73, 100, 1100, 2010, 3050, 3051, 3130, 3172, 3207):
                if B+3043 > eta:
                    continue
                for C in {B+3053, B+3100, B+4000, eta-10}:
                    if C < B+3053 or C > eta+10:
                        continue
                    if any(B <= z <= C for _,z,_ in ds):
                        counts['eligible divisors'] += 1
                        continue
                    options.append((B,C))
            if not options:
                continue
            v = 0
            for d,z,_ in ds:
                if z > 150:
                    continue
                for u in divisors(diff(n,d)):
                    if 3050 < degree(u) < eta-z-3050:
                        v += mu_k(d,3)
            big = [i for i in indexes if sz[i] > 3050]
            assert 1 <= len(big) <= 2
            for B,C in options:
                eps = (C < 3125)-(B > 3050)
                theta = sum(y for _,z,y in ds if z < B)
                assert mu_k(n,1) == -theta + eps*v, (indexes,B,C)
                counts['prefix identities'] += 1
                if len(big) == 2:
                    assert eps != 0
                    assert all(sz[i] > C if eps > 0 else sz[i] < B for i in big)
                    counts['positive correction' if eps > 0 else 'negative correction'] += 1
                    if big[0] == big[1]:
                        counts['square of large prime'] += 1
                else:
                    assert sz[big[0]] > C and eta-sz[big[0]] < B
                    assert not eps*v
    assert min(counts[k] for k in ('positive correction','negative correction',
                                  'square of large prime','eligible divisors'))
    return counts


if __name__ == '__main__':
    print(dict(check_scales()), flush=True)
    print(dict(check_divisors()), flush=True)
    run_lean(319, 'LowerSixDivisor')
