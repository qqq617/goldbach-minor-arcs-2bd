"""Integer tests for Section 315. These checks have no analytic inputs."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from check_296 import run_lean


def divisors(m):
    return [d for d in range(1, m + 1) if m % d == 0]


def check_315():
    counts = Counter()
    for p, q in [(3, 5), (5, 7), (7, 11), (11, 13), (13, 17)]:
        s = p*q
        R = isqrt(s)
        shifts = [r for r in range(-R, R + 1) if gcd(r, s) == 1]
        for t, d in product((1, 2, p, q, s, 2*s), range(1, 2*s+1)):
            g = gcd(t, s)
            s1 = s//g
            hits = defaultdict(set)
            for r in shifts:
                idx = t//g*d*pow(r, -1, s1) % s1
                n = idx - s1 if 2*idx > s1 else idx
                assert (n*r - (t//g)*d) % s1 == 0
                assert (n == 0) == (d % s1 == 0)
                counts["inverse residues"] += 1
                if n:
                    hits[abs(n).bit_length()].add(r*n)
                else:
                    counts["zero class"] += 1
            for k, values in hits.items():
                assert len(values) <= 1+2*R*((1 << k)-1)//s1
                assert all(z != 0 for z in values)
                counts["distinct products"] += len(values)
        for C in (1, p, q, s, 2*p, 2*q, 2*s):
            for g in divisors(s):
                s1 = s//g
                W = C//gcd(s1, C)
                assert gcd(W, C//W) == gcd(W, s1) == 1
                for x in range(1, s1+1):
                    if gcd(x, s1) != 1:
                        continue
                    d = pow(x*W, -1, s1)
                    b = (x*W*d-1)//s1
                    assert (x*W)*(d*W)-b*s1*W == W
                    assert s1*W % C == 0
                    assert (d*W-b*s1) % W == 1 % W
                    counts["exact divisors"] += 1
        for L in (1, p, q, s, s+1):
            ds = {k*d for d in range(1, L+1) for k in divisors(2*s)}
            assert len(ds) <= len(divisors(2*s))*L
            for D in ds:
                u = s//gcd(s, D)
                assert D*u % s == 0
                assert Fraction(1, D*u*u) <= Fraction(gcd(s, D), s*D)
                counts["full denominator scales"] += 1
    for b, k, h, m in product(range(1, 8), repeat=4):
        for j in divisors(k*h):
            I, T, S, C, D = m, b, h, j, k
            X, Y, U = I*k*b, T*j*b, b
            V, kap, g = b+m, 2, k
            scale = Fraction(S*C*D*V**2, X*Y)
            dstar = Fraction(D, kap)
            dual_i = Fraction(C*V**2, I)
            dual_t = Fraction(S*kap*C*V**2, g*T)
            assert dual_i*dual_t/(C*V**2) == scale*k*j*U**2/(g*dstar)
            assert Fraction(S, g)/dual_t == dstar*S/(X*j*U*scale)
            counts["dual lengths"] += 1
    for p, r, u in product(range(470, 501), range(360, 503, 5), range(250, 1001, 25)):
        if r > p+2:
            continue
        assert 2+max(0, 1000-p-2*u, 1000-p-u-r, 1000-p-r) <= 260
        assert max(-r, r-2*p, r-1000) <= -360
        counts["large common divisors"] += 1
    for p, u in product(range(470, 501), range(251)):
        assert 2+max(2*u-p, u-p, Fraction(7000, 32)) <= 260
        counts["small common divisors"] += 1
    print(dict(counts), flush=True)


if __name__ == "__main__":
    check_315()
    run_lean(315, "SemiprimeSwitch")
