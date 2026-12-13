"""Integer and exponent checks for notes 392–394."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm
from random import Random

from check_296 import run_lean


def collisions():
    rng = Random(392394)
    total = joined = cancelled = both = reduced = 0
    for _ in range(4000):
        v = rng.choice([1, 2, 3, 5, 6, 10, 15, 21, 30, 42, 70])
        w = rng.randrange(1, 11)
        d = rng.randrange(1, 41)
        H = rng.randrange(1, 81)
        if gcd(H, w) > 1:
            continue
        U = rng.randrange(2, 23)
        M = rng.randrange(3, 23)
        table = {}
        for u in range(U, 2*U):
            for r in range(M, 2*M):
                g = gcd(d*u, v*r)
                if (v*r) % (g*w):
                    continue
                k = v*r//(g*w)
                if gcd(k, w) != 1:
                    continue
                delta = gcd(k, H)
                p = k//delta
                gamma = gcd(delta, v)
                assert gcd(w, delta) == 1
                assert r % ((w//gcd(w, v))*(delta//gamma)) == 0
                a = d*u//g
                alg = ((k-1)*pow(a, -1, k)) % k
                t = F((H*alg) % k, k)
                assert t.denominator == p
                assert ((H//delta)*(k-1)*pow(a, -1, p)) % p == t.numerator
                g0 = gcd(g, d)
                g1 = g//g0
                assert u % g1 == 0 and a == (d//g0)*(u//g1)
                key = (g.bit_length(), delta, t)
                if key in table:
                    au, gu, ru, ku, eu, bu = table[key]
                    assert ku == k
                    assert (au-a) % p == 0
                    assert lcm(ku//delta, p) <= v*lcm(ru, r)
                    if eu == g0:
                        assert (bu-u//g1) % p == 0
                    joined += 1
                    both += gu != g
                else:
                    table[key] = (a, g, r, k, g0, u//g1)
                total += 1
                cancelled += delta > 1
                reduced += gamma > 1
        # Neighbouring unequal frequencies suffice to check the spacing.
        fs = sorted({key[2] for key in table})
        if len(fs) > 1:
            for s, t in zip(fs, fs[1:]+[1+fs[0]]):
                assert v*(2*M-1)**2*(t-s) >= 1
    assert min(total, joined, cancelled, both, reduced)
    print("Frequencies, shared, changed gcd, reduced, common with v",
          total, joined, both, cancelled, reduced)


def finite_gram():
    # Complete cyclic sums with the finite Fourier characters recorded by
    # their indices. The integer Gram matrices include signed columns.
    rng = Random(393)
    entries = nondiagonal = 0
    for _ in range(640):
        q = rng.randrange(1, 45)
        H = rng.randrange(1, 50)
        size = rng.randrange(3, 10)
        p = [[rng.randrange(-6, 7) for _ in range(4)] for _ in range(size)]
        aa = [defaultdict(int) for _ in range(size)]
        for u in range(size):
            for r in range(6):
                inv = rng.randrange(q)
                aa[u][(inv*H) % q] += rng.randrange(-5, 6)
        gram = [[sum(aa[u][m]*aa[t].get(m, 0) for m in aa[u])
                 for t in range(size)] for u in range(size)]
        bound = max(sum(abs(g) for g in row) for row in gram)
        for j in range(4):
            norm = sum(sum(p[u][j]*aa[u].get(m, 0) for u in range(size))**2
                       for m in range(q))
            exact = sum(p[u][j]*p[t][j]*gram[u][t]
                        for u in range(size) for t in range(size))
            assert exact == norm <= bound*sum(row[j]**2 for row in p)
            nondiagonal += exact != sum(gram[u][u]*p[u][j]**2 for u in range(size))
            entries += 1
    assert nondiagonal
    print("Contracted columns, nonzero cross terms", entries, nondiagonal)


def exponents():
    rng = Random(394)
    large = short = new = 0
    for idx in range(32000):
        # Units are 1/8000 of log S. The first 32 points are the corner.
        if idx < 32:
            R, r, u, b0, ds, d, omega = 3000+1000*(idx % 2), 3000, 2000, 0, 0, 0, 0
        else:
            R = rng.randint(2286, 4000)
            r = min(R, 3000)
            u = rng.randint(0, 2000)
            b0 = rng.randrange(301)
            ds = rng.randrange(201)
            d = b0+ds+rng.randrange(301)
            omega = rng.randint(-500, 1200)
        Y = 16000+2*d-b0-ds-2*r
        VL = 16000-Y
        T = 3*r+u+b0-d+omega
        old = 2*r+2*T-VL-2*Y
        now = [old-u, 2*r+2*R-VL-Y, r+R+T-u-VL-Y, 2*T-2*R-VL-Y]
        assert all(x <= y for x, y in zip(now, [2*omega, 0, omega, 2*omega]))
        assert 2*r <= 3*2000
        assert 4*r <= 8000+4000 and 2*r+2000 <= 8000
        if idx < 32:
            assert now[0] == now[2 if R == 4000 else 3] == 0
        new += old > 2*omega
        x = r+rng.randrange(100)
        i = rng.randrange(12000)
        j = rng.randint(0, i)
        t = max(x+R, j)+rng.randrange(100)
        T1 = max(t, i)+rng.randrange(500)
        cost = min(0, T1-t-u)
        if i < x+R:
            short += 1
            assert max(i, x+R)+max(j, x+R) == 2*(x+R)
        else:
            large += 1
            assert cost+max(j, x+R) <= max(T1-u, x+R)
            assert cost+max(j, x+R)-i <= T1-t-u
    print("Short, transformed, outside old bound", short, large, new)


if __name__ == "__main__":
    collisions()
    finite_gram()
    exponents()
    run_lean(394, "CommonAverage")
