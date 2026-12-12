"""The fixed-half replacement in note 325, with gaps between actual divisors."""
from collections import Counter
from random import Random
from math import isqrt
from check_323 import finite
from check_324 import check_scales

from check_296 import run_lean


def integer_checks(limit=24000):
    div = [[] for _ in range(limit+1)]
    large = [1]*(limit+1)
    for d in range(1, limit+1):
        prime = d > 1 and len(div[d]) == 1
        for n in range(d, limit+1, d):
            div[n].append(d)
            if prime:
                large[n] = d
    mu = [0, 1]
    for n in range(2, limit+1):
        mu.append(-sum(mu[i] for i in div[n][:-1]))
    mu2 = [sum(mu[i]*mu[n//i] for i in div[n]) for n in range(limit+1)]
    counts = Counter()
    for z in (2, 3, 4, 6, 7, 9, 11, 15, 19, 23, 29, 32, 47, 61, 113):
        for n in range(2, min(z**3,limit)+1):
            ds = div[n]
            gaps = sum(b > z*a for a,b in zip(ds,ds[1:]))
            if not gaps:
                continue
            counts['gaps'] += gaps
            counts['integers and cuts'] += 1
            assert large[n] > z
            g = n
            while large[g] > z:
                g //= large[g]
            assert g <= z
            a = n//g
            if a == isqrt(a)**2:
                counts['large square'] += 1
            assert mu2[a] == 1+3*mu[a]
            half2 = -sum((1+(d <= z))*mu2[d] for d in ds if n//d > z)
            assert half2 == 2*mu[n]
    assert counts['large square'] > 0
    return dict(counts)


def long_slots():
    g = Random(325)
    counts = Counter()
    a = 10**6
    for _ in range(45000):
        q = g.randint(529000,562500)
        x = g.randint(133600,q+210-394500)
        w = g.randint(394500,q+210-x)
        b = g.randint(q-62500,500000)
        h, t = q-w, x+q-b
        assert h-t <= -28100 and 2*h-b <= -164000
        assert 7*a+64*(250000-t+3*t+q-w-a+11200) <= 0
        p = g.randint(133600,w//2)
        v = w-p
        if v > 277400:
            counts['apply 323'] += 1
        else:
            counts['select divisor'] += 1
            assert v >= 197250
            assert 3*21200+2*q-a-v <= -8650
            assert a-w-q >= 8390
        if w >= 400800:
            counts['possible three'] += 1
            assert a-w-q >= 8390
    return dict(counts)


if __name__ == '__main__':
    print(integer_checks(), long_slots(), flush=True)
    print(finite(), check_scales(), flush=True)
    run_lean(325, 'LowerSixDivisor', 'HalfDivisor', 'FourHalfWeight')
