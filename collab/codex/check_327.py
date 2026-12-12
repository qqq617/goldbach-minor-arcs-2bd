"""Finite tests for the layer and character bookkeeping of note 327."""
from cmath import exp
from itertools import product
from math import gcd, pi, prod, sqrt
from random import Random
from check_296 import run_lean


def phase(a, d):
    return exp(2j*pi*(a % d)/d)


def units(m):
    return [k for k in range(m) if gcd(k, m) == 1]


def character_table(factors):
    tables = []
    for p in factors:
        g = next(g for g in units(p) if len({pow(g, k, p) for k in range(p-1)}) == p-1)
        tables.append([{pow(g, n, p): phase(n*i, p-1) for n in range(p-1)}
                       for i in range(p-1)])
    q = prod(factors)
    return [{n: prod(c[n % p] for c, p in zip(chars, factors)) for n in units(q)}
            for chars in product(*tables)]


def gauss():
    n = 0
    for primes in [(3,), (5,), (7,), (3, 5), (5, 7), (3, 5, 7)]:
        b = prod(primes)
        w = units(b)
        table = character_table(primes)
        for z in w:
            df = [sum(phase(z*m, b)*chi[m].conjugate() for m in w)/len(w)
                  for chi in table]
            assert max(map(abs, df)) <= sqrt(b)/len(w)+1e-10
            for m in w:
                assert abs(sum(a*chi[m] for a, chi in zip(df, table))-phase(z*m, b)) < 1e-10
                n += 1
    return n


def solve_crt(u, b, s):
    return (u*pow(s, -1, b)) % b, (u*pow(b, -1, s)) % s


def local():
    rng = Random(327)
    stat = [0, 0, 0, 0, 0]
    for _ in range(16000):
        star = 19
        primes = [p for p in [3, 5, 7, 11] if rng.randrange(2)] + [star]
        s = prod(primes)
        l = prod(p**rng.randrange(3) for p in primes[:-1])*13**rng.randrange(4)
        q = s*l*17
        C = prod(p**rng.randint(0, val(q, p)) for p in primes+[13, 17])
        D0 = q//C
        b2 = prod(p**rng.randint(0, val(D0, p)) for p in primes+[13, 17])
        u = rng.randint(1, 90)
        g = gcd(b2*u, s)
        s1 = s//g
        b = prod(p for p in primes if s1 % p == 0 and C % (p*p) == 0)
        s2 = s1//b
        kappa = s2//gcd(s2, C)
        assert l % b == 0 and (s//star) % b == 0 and D0 % (b2*kappa) == 0
        r = next(n for n in range(u, u+100) if gcd(n, s) == 1)
        z = 2*b2*u//g
        w1, w2 = solve_crt(z, b, s2)
        m = rng.randint(1, 1000)
        assert gcd(z, s1) == 1
        assert abs(phase(m*pow(r, -1, s)*2*b2*u, s)
                   -phase(m*pow(r, -1, b)*w1, b)*phase(m*pow(r, -1, s2)*w2, s2)) < 1e-10
        e, C1 = 1, C
        for p in primes:
            if b % p:
                continue
            j = val(C, p)
            d = rng.randint(0, j)
            e *= p**rng.randint(0, max(2-d, 0))
            C1 //= p**(j-d)
        assert C % (C1*e) == 0 and gcd(C, s2) == gcd(C1, s2)
        W = C1//gcd(C1, s2)
        assert gcd(s2, W) == 1 and s2*s2*W*e <= s2*kappa*C
        assert pow(w2*pow(r, -1, s2)*e*W, -1, s2) == r*pow(w2*e*W, -1, s2) % s2
        for i, ok in enumerate((True, b != 1, b % 3 == 0 and b > 3, e != 1, g != 1)):
            stat[i] += int(ok)
    return stat


def val(n, p):
    i = 0
    while n % p == 0:
        i += 1
        n //= p
    return i


if __name__ == '__main__':
    print(gauss(), local(), flush=True)
    run_lean(327, 'OneColumnTransform')
