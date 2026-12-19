"""Exact finite switch and rational upper-bound ledger; not an analytic proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mu(n):
    x, j = n, 0
    p = 2
    while p * p <= x:
        if x % p == 0:
            x //= p
            j += 1
            if x % p == 0:
                return 0
        p += 1
    return (-1) ** (j + (x > 1))


def phi_ratio(n):
    return F(sum(gcd(i, n) == 1 for i in range(n)), n)


def modinv(x, m):
    return 0 if m == 1 else pow(x, -1, m)


def finite_switch():
    cases = g_nontrivial = nonunit_orig = valid_units = 0
    for A in range(22, 85, 2):
        for delta in range(1, 7):
            if gcd(A, delta) != 1:
                continue
            for m in range(1, A):
                if gcd(delta, m) != 1:
                    continue
                g = gcd(A, m)
                A0, m0 = A // g, m // g
                assert gcd(A0, m0) == 1
                exact_mean = (phi_ratio(m0)
                              * sum(F(mu(e), e) for e in divs(A)
                                    if gcd(e, m0) == 1))
                assert exact_mean == phi_ratio(A*m)
                # Nonconstant, signed, integer actual profile; includes c'=1.
                def weight(cp):
                    return ((-1) ** cp) * (cp + 1) if 1 <= cp <= 11 else 0
                de = divs(A)
                for u in range(1, min(A//m+1, 18)):
                    n0 = A - u*m
                    if n0 <= 0:
                        continue
                    t0 = n0//g
                    direct = {}
                    switched = {}
                    for cp in range(1, 12):
                        if n0 % (delta*cp) == 0 and gcd(delta*cp, A) == 1:
                            q = n0//(delta*cp)
                            assert q % g == 0
                            direct[(cp, q//g)] = weight(cp)
                    for v in range(1, t0+1):
                        for e in de:
                            d = delta*e*v
                            if (A0-u*m0) % d:
                                continue
                            cp = t0//(delta*v)
                            if not weight(cp):
                                continue
                            assert gcd(m0, d) == 1
                            valid_units += 1
                            s = gcd(A0, d)
                            r, Astar = d//s, A0//s
                            assert gcd(Astar, r) == 1
                            nonunit_orig += s > 1
                            for h in [-3, -1, 0, 2, 9]:
                                assert (
                                    h * A0 * modinv(m0, d)
                                    - s * h * Astar * modinv(m0, r)
                                ) % d == 0
                            rec = cp, v
                            switched[rec] = switched.get(rec, 0) + mu(e)*weight(cp)
                    assert direct == {k:v for k,v in switched.items() if v}
                    g_nontrivial += g > 1
                    cases += 1
    return cases, g_nontrivial, valid_units, nonunit_orig


def frame():
    rt = lambda s: F(s)
    q_lo, q_hi = rt(".562400"), rt(".562500")
    short_r = rt(".002620")
    emax = gmax = rt(".004000")
    y = (rt(".259950"), rt(".260050"))
    z = (rt(".289950"), rt(".290050"))
    xlo, tlo = rt(".149950"), rt(".299950")
    output = []
    for q, d, e, g, yy, zz, frac_z in product(
        (q_lo, q_hi), (F(0), short_r), (F(0), emax), (F(0), gmax),
        y, z, (F(0), F(1))
    ):
        r = 1-q+d+e-g
        h = r-yy
        zz -= g*frac_z
        b = xlo+tlo-g*(1-frac_z)
        assert b > r and zz > h
        output.append((r, h, 2*(h-zz), zz+r-3*yy))
    # Loose frame, uniform independent of which true slot absorbs g.
    rmax, hmax = rt(".444220"), rt(".184270")
    estimate_a = 2*(hmax-rt(".285950"))
    estimate_b = rt(".290050")+rmax-3*y[0]
    assert len(output) == 128
    assert max(a[0] for a in output) == rmax
    assert max(a[1] for a in output) == hmax
    assert max(a[2] for a in output) <= estimate_a == rt("-.203360")
    assert max(a[3] for a in output) <= estimate_b == rt("-.045580")
    assert estimate_b/4+short_r == rt("-.008775")
    assert rt(".700150")+3*short_r/4 < rt(".750000")
    assert rt(".400000")-rt(".559880") == rt("-.159880")
    assert rt(".200000")+rt(".125000")-rt(".559880") == rt("-.234880")
    return len(output), tuple(float(max(a[i] for a in output)) for i in range(4))


if __name__ == "__main__":
    print("exact switched counts", finite_switch())
    print("correlated corners and maxima", frame())
