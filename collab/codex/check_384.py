"""Integer and rational regression checks for notes 383 and 384."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from random import Random

from check_296 import run_lean


def differences(stats):
    rng = Random(383)
    # p=p', u=u' only when both have been divided out.
    for _ in range(600):
        p = rng.choice((53, 73, 101, 107))
        g = rng.randrange(1, 40)
        a, b = (rng.choice((2, 3, 5, 7, 11, 13)) for _ in range(2))
        d = gcd(a, b)
        u, w = a//d, b//d
        assert gcd(u, w) == 1
        modulus = g*a*b//d
        q0, q = p*p, p*p*u*w
        assert q % q0 == 0 and gcd(modulus, q0) == 1
        j = g*a*p*w
        assert j == modulus*p
        h = rng.randint(max(u, w), 18)
        lines = Counter(p*(u*i-w*l) for i in range(-h, h+1) if i
                        for l in range(-h, h+1) if l)
        for value, n in lines.items():
            assert value % p == 0
            assert n <= 1+2*h//max(u, w)
        assert lines[0] == 2*(h//max(u, w))
        stats['pairs'] += sum(lines.values())
        stats['same_auxiliary' if u == w else 'different_auxiliary'] += 1
        stats['zero'] += lines[0]
        if gcd(modulus, q) != 1:
            stats['nonunit_on_full_level'] += 1
        for k in (p, 2*p, 4*p, 8*p, 16*p, 32*p, 64*p):
            count = sum(n*n for value, n in lines.items() if k <= abs(value) < 2*k)
            assert count*max(u, w)**2*p <= 18*h*h*k
            stats['squared_lines'] += int(count > 0)


def short(stats):
    # Check exact unweighted Parseval on subsets via counts of residue collisions.
    rng = Random(1984)
    for _ in range(8000):
        s = rng.randrange(5, 256)
        v = rng.randrange(1, 32)
        r = rng.randrange(1, s)
        if gcd(v, s) > 1:
            continue
        residues = Counter(pow(v*i, -1, s) for i in range(-r, r+1)
                           if i and gcd(i, s) == 1)
        assert sum(n*n for n in residues.values()) <= 4*r
        stats['periods'] += 1
        stats['double_residue'] += int(max(residues.values()) == 2)
        T = rng.randint(1, s)
        D = rng.randint(1, T)
        D0 = D*rng.randint(1, 20)
        Q = s*s*rng.randint(1, 4)
        N = min(F(r), F(D*s, T))
        assert N*N*T <= D0*s*r
        assert N*N*T*T <= D*D*Q
        stats['dilations'] += int(D > 1)
        u, m = rng.randint(1, 6), rng.randint(1, 100)
        ratio = F(T, s*r*u*m)
        assert ratio <= 1 and F(s*r, T)*ratio*u*m == 1


def verify(stats, label, v, s, q):
    eps = F(1, 10000)
    theta = F(7, 64)
    f, h = v-q, v+q-1
    a = max(F(0), f+h-s)+eps
    assert 0 < a < f and f+a < v-s and h < s and f+h-s < a
    assert 2*theta*(h+s+a) < h
    for t in (F(0), a/2, a):
        beta = s+t
        E = (v+q)/2+3*beta/2-1
        delta = max(F(0), F(1, 4)-beta)
        J = min(f/2, max(F(0), 3*(f+t)-25*s/32)/4)
        cost = E+J+theta/2+delta/2
        assert cost+f-a+h/2-s < -eps
        if t == a and E+theta+f-a+h/2-s >= 0:
            stats['old_repeated_prime_fails'] += 1
        if label == 'largest':
            B = E+delta
            assert beta < 2*h and s < 7*(s-h)
            assert B+J+max(F(0), beta-h-6*beta/17)/2 < -eps
            assert B+(f-h)/2+t < -eps
            assert B+theta*(beta+t)-h/2 < -eps
        else:
            assert cost < -eps
    stats[label] += 1


def choices(stats):
    rng = Random(384)
    samples = [(18375, 18375, 18375, 18375, 26500, i)
               for i in (52900, 53500, 54500, 55000, 56250)]
    samples.extend([(13938, 13938, 22812, 22812, 26500, 52900),
                    (13938, 19937, 19937, 19937, 26251, 52900),
                    (20000, 20000, 20000, 20000, 20000, 56250)])
    for _ in range(40000):
        k = rng.choice((26500, rng.randint(20000, 26500)))
        q = rng.choice((56250, 52900, rng.randint(52900, 56250)))
        a = rng.randint(13938, (100000-k)//4)
        b = rng.randint(a, (100000-k-a)//3)
        c = rng.randint(b, (100000-k-a-b)//2)
        d = 100000-k-a-b-c
        if d <= k:
            samples.append((a, b, c, d, k, q))
    for row in samples:
        a, b, c, d, k, q = (F(i, 100000) for i in row)
        assert a <= b <= c <= d <= k <= F(265, 1000)
        assert a+b+c+d+k == 1
        v = a+c+k
        assert (1+a)/2 <= v <= (1+k)/2
        if 2*(v+q-1) <= k+F(5, 10000):
            verify(stats, 'middle', v, c, q)
        elif (5*v+167*k/32-q >= F(39983, 10000)
              or 3*v+(F(167, 32)+F(22, 17))*k-3*q >= F(19984, 10000)):
            verify(stats, 'other_triple', b+c+d, c, q)
        else:
            verify(stats, 'largest', v, k, q)


if __name__ == "__main__":
    result = Counter()
    differences(result)
    short(result)
    choices(result)
    print(dict(result), flush=True)
    for key in ('middle', 'other_triple', 'largest', 'old_repeated_prime_fails',
                'periods', 'dilations', 'double_residue', 'same_auxiliary',
                'different_auxiliary', 'nonunit_on_full_level', 'zero'):
        assert result[key] > 0
    run_lean(384, "FiveMiddle")
