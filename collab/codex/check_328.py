"""Finite coefficient, trace and interpolation checks for 327(7) and 328."""
from random import Random
from math import gcd
from itertools import product
from fractions import Fraction as Rat
from check_296 import run_lean


def divs(a):
    return [d for d in range(1, a+1) if a % d == 0]


def mu(d):
    ans = 1
    for p in divs(d)[1:]:
        if d % p:
            continue
        d //= p
        ans = -ans
        if d % p == 0:
            return 0
    return ans


def multiples():
    n, mixed = 0, 0
    for i, b, u in product([1, 2, 3, 6, 15, 30, 42, 70, 105], range(1, 65), range(1, 65)):
        i1 = gcd(i, b)
        i2 = gcd(i//i1, u)
        i3 = i//(i1*i2)
        assert b*i2*i2*i3 % i == 0
        for j in range(1, 37):
            assert (b*u*j % i == 0) == (j % i3 == 0)
        mixed += min(i1, i2, i3) > 1
        n += 1
    return n, mixed


def labels():
    n = 0
    for q in (6, 10, 15, 21, 30, 35, 42, 66):
        mq = [(i, mu(i)) for i in divs(q)]
        for j, m in product(range(1, 100), range(1, 89)):
            b = 1
            while (p := gcd(j//b, q)) > 1:
                b *= p
            j1 = j//b
            for l in divs(gcd(j1, m)):
                assert gcd(l, q) == 1
                for j2 in (j1//l, j1//l*2, j1//l*5):
                    index = j2*(m//l)
                    value = sum(s*index for i, s in mq if j2 % i == 0)
                    assert value == (index if gcd(j2, q) == 1 else 0)
                    n += 1
    return n


def trace():
    n = 0
    for d in [2, 3, 5, 7, 11, 13]:
        for k in [1, 2, d, 17]:
            Q1 = d*k
            for t in range(1, 17):
                c = t*Q1
                for a in range(1, 45):
                    if gcd(a, c) != 1:
                        continue
                    w = pow(a, -1, c)
                    b = (a*w-1)//c
                    j = b*pow(a, -1, d) % d
                    assert sum((b-a*l) % d == 0 for l in range(d)) == 1
                    assert a*(w-c*j)-((b-a*j)//d)*(d*c) == 1
                    n += 1
    return n


def interpolation():
    rng = Random(328)
    th = Rat(7, 64)
    small = large = 0
    for _ in range(60000):
        D, V, G, T = [rng.randrange(1, 701) for _ in range(4)]
        X = rng.randrange(-651, 701)
        cost = min(T-2*D-2*V, X+min(G, V))+2*th*D
        assert cost <= X+G+th*max(0, T-X-3*G)
        small += T < X+3*G
        large += T >= X+3*G
    assert small and large
    return small, large


if __name__ == '__main__':
    print(multiples(), labels(), trace(), interpolation(), flush=True)
    run_lean(328, 'CrossedRightFactor')
