"""Finite prime characters, one-hit sums and truncation endpoints in 412."""
import cmath
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd

from check_296 import run_lean


def logs(t):
    for g in range(2, t):
        index = {pow(g, j, t): j for j in range(t-1)}
        if len(index) == t-1:
            return index
    raise ValueError(t)


def finite():
    primes = (11, 13, 17, 19, 23, 29, 31)
    symbols = rows = trials = forbidden = mistakes = 0
    worst = 0.
    for t in primes:
        ix = logs(t)
        root = [cmath.exp(2j*cmath.pi*h/(t-1)) for h in range(t-1)]

        def chi(h, n):
            return root[(h*ix[n % t]) % (t-1)] if n % t else 0j

        for h in range(1, t-1):
            tau = sum(chi(h, a)*cmath.exp(2j*cmath.pi*a/t) for a in range(1, t))
            assert abs(abs(tau)**2-t) < 1e-10
        for K in (2, 3, 5):
            tri = {k: K-abs(k) for k in range(1-K, K) if k}
            short = {h: sum(n*chi(h, k).conjugate() for k, n in tri.items())
                     for h in range(t-1)}
            assert abs(short[0]-K*(K-1)) < 1e-10
            assert all(abs(short[h]) < 1e-10 for h in range(1, t-1, 2))
            assert abs(sum(abs(b)**2 for b in short.values())
                       -(t-1)*sum(n*n for n in tri.values())) < 1e-9
            # Sevenfold product of the positive half, computed in residue classes.
            coeff = {1: 1}
            for _ in range(7):
                new = defaultdict(int)
                for c, count in coeff.items():
                    for k in range(1, K):
                        new[c*k % t] += count*(K-k)
                coeff = new
            for h in range(2, t-1, 2):
                lhs = (short[h]/(K*K))**7
                rhs = (2/K**2)**7 * sum(n*chi(h, a).conjugate() for a, n in coeff.items())
                assert abs(lhs-rhs) < 1e-10
                symbols += 1

            for A, r, (u, v) in product((4, 12, 18), range(1, 5), ((5, 7), (7, 5))):
                M = [0j]*(t-1)
                direct = units = 0
                for c0, d0, s in product(range(1, 14), range(1, 6), primes):
                    c, d = v*c0, u*d0
                    if (gcd(c, d) != 1 or gcd(s, A*c) != 1 or (s-t) % r
                            or (c0-d0*s) % r):
                        continue
                    for Y in range(1, 21):
                        Z = s*Y
                        L, rem = divmod(d*Z+A*r, c)
                        if rem:
                            continue
                        rows += 1
                        W = (1+Y)*(1+c0)
                        units += W*int(Z*c % t != 0)
                        forbidden += int(Z*c % t == 0)
                        for k, n in tri.items():
                            if (Z-k*c) % t == 0:
                                assert Z*c % t and t != s and (c0-d0*t) % r == 0
                                Y2 = (Z-k*c)//t
                                assert d*t*Y2+A*r == c*(L-k*d)
                                direct += W*n
                        for h in range(t-1):
                            M[h] += W*chi(h, Z)*chi(h, c).conjugate()
                assert abs(M[0]-units) < 1e-10
                reconstructed = sum(short[h]*M[h] for h in range(t-1))/(t-1)
                wrong = sum(short[h].conjugate()*M[h] for h in range(t-1))/(t-1)
                err = abs(reconstructed-direct)
                assert err < 1e-7
                worst = max(worst, err)
                mistakes += int(abs(wrong-direct) > .5)
                trials += 1
    assert forbidden and mistakes
    print("twists:", symbols, "rows:", rows, "nonunits:", forbidden,
          "identities:", trials, "wrong conjugations:", mistakes, "maximum error:", worst)
    corners = []
    for x, y, z, p, e, b in product((22999, 23001), (22999, 23001), (22999, 23001),
                                    (49999, 50000), (6249, 6250), (0, 600)):
        if x <= y <= z:
            f = 100000-y-z-p-b
            h = 2*(p+e)+f-100000
            k = x-h-120
            assert k >= 6377 and f-k < -2370
            fees = (13*1650+max(0, 2*x-7*k)-x, x-Q(k, 2)-19900)
            assert fees[0] <= -186 and fees[1] < -80
            corners.append(fees)
    print("vertices:", len(corners), "maxima:",
          [float(max(row[i] for row in corners)/100000) for i in (0, 1)])


if __name__ == "__main__":
    finite()
    run_lean(412, "SecondPrimeCharacters")
