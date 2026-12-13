"""Integral and rational checks for 376–378, plus one holomorphic test."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

from check_254 import mobius
from check_256 import divisors
from check_283 import TAU
from mpmath import mp


def inclusion(stats):
    for A, l, u, v in product((182, 330, 554, 1378), range(2, 35), (2, 3, 5), (3, 5, 7)):
        if gcd(A, u*v) != 1 or u == v:
            continue
        for c, g in product(range(2, 26), range(1, 9)):
            z = c+l*g
            if gcd(c, z) != 1 or gcd(A, c*z) > 1 or gcd(c*z, u*v) > 1:
                continue
            mod = l*u*v
            first = A*pow(c, -1, l*u) % (l*u)
            true = [m for m in range(first, mod, l*u) if (m*z-A) % (l*v) == 0]
            assert len(true) == 1
            m = true[0]
            val = 0
            for t in divisors(gcd(A, l)):
                assert m % t == 0
                assert (A//t-m//t*c) % (l//t) == 0
                val += mobius(t)
                stats["inclusions"] += 1
            assert val == (1 if gcd(A, l) == 1 else 0)
            stats["classes"] += 1
            stats["nonunit"] += not val
            stats["l_shares_right"] += gcd(l, u*v) > 1


def scales(stats):
    # Exact rational exponents. All variables on this grid have denominator 100000.
    rng = Random(378)
    M = 10**5
    for _ in range(36000):
        r0 = rng.randint(30400, 35190)
        v = rng.randint(0, M-r0-1000) if rng.randrange(3) == 0 else rng.randint(0, 10)
        gamma = rng.randint(-v-r0, 8)
        U = rng.randint(0, 8)
        r1 = r0+max(0, gamma, U)+1
        assert 30000 <= r1 <= 35220 and v+r1 <= M
        T = M+r0+v+gamma
        assert M <= T <= M+v+r1
        star = max(0, v+r1-35250)
        if v >= 10 or T < 129000:
            g = min(0, gamma)
            assert max(3*F(g, 8)+F(star-v, 2), F(g, 8)-3*F(v, 4)) <= -5
            stats["power"] += 1
        else:
            assert star == 0 and T <= 135250
            stats["log"] += 1
        stats["raised"] += star > 0


def test_holomorphic(stats):
    # F(y) = exp(-2 pi y) J_11(4 pi sqrt(Lambda y)).
    # The dual is exp(-2 pi (Lambda+z)) I_11(4 pi sqrt(Lambda z)).
    # Compare actual Fourier coefficients of D^6 Delta(Dz) at level 30.
    mp.dps = 48
    Q = 30
    worst = mp.mpf(0)
    for p, lam in product((1, 2, 6, 10, 15, 30), ("0.04", "0.8", "1.7")):
        W, lam = Q//p, mp.mpf(lam)
        Y = mp.sqrt(Q*p)
        limit = int(40*Y)
        assert limit < len(TAU)
        freq = [mp.expjpi(2*mp.mpf(i)/p) for i in range(p)]
        source = [0]
        dual = [0]
        for n in range(1, limit+1):
            z = n/Y
            t = 4*mp.pi*mp.sqrt(lam*z)
            norm = mp.exp(-2*mp.pi*z)/mp.power(n, mp.mpf("5.5"))
            source.append(norm*mp.besselj(11, t))
            dual.append(norm*mp.exp(-2*mp.pi*lam)*mp.besseli(11, t))
        for D, a in product(divisors(Q), range(p)):
            if gcd(a, p) != 1:
                continue
            d = pow(a*W, -1, p)
            E = D*W//gcd(D, W)**2
            s = D**6*mp.fsum(TAU[n//D]*source[n]*freq[a*n % p]
                             for n in range(D, limit+1, D))
            t = E**6*mp.fsum(TAU[n//E]*dual[n]*freq[-d*n % p]
                             for n in range(E, limit+1, E))
            err = abs(s-t)/max(1, abs(s), abs(t))
            worst = max(err, worst)
            assert err < mp.mpf("1e-36"), (p, a, D, E, lam, err)
            stats["holomorphic"] += 1
            stats["nontrivial_old"] += D != E
    return mp.nstr(worst, 5)


if __name__ == "__main__":
    counts = Counter()
    inclusion(counts)
    scales(counts)
    print(dict(counts), flush=True)
    error = test_holomorphic(counts)
    print(dict(counts), "max error", error)
    assert min(counts.values()) > 0
