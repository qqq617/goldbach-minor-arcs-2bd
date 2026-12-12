"""Integer checks of the two local calculations in notes 330–333."""
from math import gcd, isqrt
from random import Random
from collections import Counter, defaultdict
from check_296 import run_lean


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def convolution():
    # Check Hecke multiplication including non-coprime indices and a
    # nontrivial central character. All arithmetic is integral.
    rng = Random(330)
    c, nh, count, bad = 10, 0, 0, 0
    chi = lambda n: 0 if gcd(n, c) > 1 else (1 if n % 5 in (1, 4) else -1)
    coeff = {1: 1}
    for n in range(2, 25*29+1):
        p = next((d for d in range(2, isqrt(n)+1) if n % d == 0), n)
        if n == p:
            coeff[n] = rng.randint(-2, 4)
        else:
            q = n//p
            coeff[n] = coeff[p]*coeff[q] - (chi(p)*coeff[q//p] if q % p == 0 else 0)
    for _ in range(160):
        i, t = rng.randint(4, 25), rng.randint(4, 29)
        layers = defaultdict(Counter)
        total, hs, raw, by_divisor = 0, Counter(), 0, 0
        for j in range(1, i+1):
            for m in range(1, t+1):
                b = rng.randint(-10, 10)
                total += b*coeff[j]*coeff[m]
                raw += b*b
                ds = divisors(gcd(j, m))
                by_divisor += len(ds)*b*b
                count += 1
                bad += int(gcd(j*m, c) != 1)
                for h in ds:
                    hs[h] += b*b
                    layers[h][j*m//h**2] += b
        assert sum(hs.values()) == by_divisor
        assert max(hs.values()) <= raw
        assert all(max(ls)*h*h <= i*t for h, ls in layers.items())
        comb = sum(chi(h)*sum(coeff[n]*v for n, v in ls.items())
                   for h, ls in layers.items())
        assert total == comb
        nh += len(layers)
    return count, nh, bad


def translation():
    # m -> z^m is a formal additive character. Orthogonality of all
    # translates is checked by a histogram of discrete logarithms.
    cases = Counter()
    for a in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        p = next(x for x in range(2, a)
                 if len({pow(x, j, a) for j in range(a-1)}) == a-1)
        logs = {pow(p, j, a): j for j in range(a-1)}
        for m in range(a):
            hist = Counter((logs[b] - logs[(b+m) % a]) % (a-1)
                           for b in logs if (b+m) % a)
            if m:
                assert hist == Counter(range(1, a-1))
            else:
                assert hist == {0: a-1}
            cases['Gauss correlations'] += 1
        for j in (1, 2, 3):
            level = 6*a**j
            for u in range(1, 3*a):
                c = a*level
                if gcd(u, c) != 1:
                    continue
                r = pow(u, -1, c)
                b = (r*u-1)//c
                for v in logs:
                    ll = (c+u*level*v)*u-u*c
                    lr = -(c+u*level*v)*b+u*r
                    ul = (r+b*level*v)*u-b*c
                    assert ll == level*u*u*v and lr % a == ul % a == 1
                    cases['conjugations'] += 1
                    for i in range(2, a-1, 2):
                        assert i*(logs[u*u*v % a]-logs[v]-2*logs[u % a]) % (a-1) == 0
                        cases['even multipliers'] += 1
        for W in range(1, 52):
            if W % a == 0:
                continue
            for x in logs:
                d = pow(W*x, -1, a)
                for y in logs:
                    e = pow(W*y, -1, a)
                    b = (W*y*e-1)//a
                    assert (x*(y*d*W-a*b)-y) % a == 0
                    cases['partial Fricke'] += 1
    return cases

def window():
    # The exponent unit is 1/100000. aa is 16 times the auxiliary exponent.
    seen = Counter()
    for n in range(57050, 57761, 5):
        for s in range(28100, n//2+1, 5):
            for q in range(54500, 56251, 25):
                gain = 2*n+3*s-200000
                if 16*gain > 16*1030+7*(q-56250):
                    seen['outside'] += 1
                    continue
                aa = 16*max(20, gain+10)
                f, h = n-q, n+q-100000
                r = s-h
                assert 16*20 <= aa <= 16*(f-100)
                assert 2*s <= 5*r <= 3*s
                assert 7*aa-16*2*s//5 <= -3900*16
                assert 32*3*aa+16*7*s-16*25*r <= -16*32*1700
                # 64^2 * 16 times the interpolated error.
                err = 7*64*(aa+16*h)+57*(279*aa+16*16*s-16*64*h)
                err += 43*64*(16*f-aa)
                assert err <= -46*64**2*16
                seen['inside'] += 1
                seen['strict extension'] += int(gain > 0)
    return seen


if __name__ == "__main__":
    print('matrix entries, layers, nonunits', convolution())
    print(translation())
    print(window(), flush=True)
    run_lean(333, "MatrixSieve", "PrimeResidue")
