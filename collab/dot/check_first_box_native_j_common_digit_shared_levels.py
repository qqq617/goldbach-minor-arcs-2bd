#!/usr/bin/env python3
"""Finite CRT, residue, and exact rational endpoint checks for the native J row blocks.
This is not a verification of the analytic row-Schur proof or the frozen statement.
"""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd


def e(n, d):
    return exp(2j*pi*(n % d)/d)


def char(p, gen, k, n):
    if n % p == 0:
        return 0j
    return next(e(k*j, p-1) for j in range(p-1) if pow(gen, j, p) == n % p)


def close(a, b):
    assert abs(a-b) < 1e-8, (a, b)


def gauss(p, gen, k):
    return sum(char(p, gen, k, a)*e(a, p) for a in range(p))


crt = 0
for L, A0, s, k, kp in product((1, 6, 12), (0, 1, 4), (43, 47), (1, 2, 3), (1, 2, 4, 5)):
    p, pp = 5, 7
    q = L*p*pp
    for h in range(q):
        actual = sum(char(p, 2, -k, a)*char(pp, 3, kp, a)*e(h*a, q)
                     for a in range((s*A0) % L, q, L))
        tail = 1 if L == 1 else e(h*s*A0*pow(p*pp, -1, L), L)
        expect = (tail * gauss(p, 2, -k) * char(p, 2, k, h*pow(L*pp, -1, p))
                  * gauss(pp, 3, kp) * char(pp, 3, -kp, h*pow(L*p, -1, pp)))
        close(actual, expect)
        crt += 1

same = diag = 0
for L, A0, s, k, kp in product((1, 6, 12), (0, 1, 4), (43, 47), (1, 2, 3), (1, 2, 3)):
    p = 5
    for h in range(L*p):
        actual = sum(char(p, 2, kp-k, a)*e(h*a, L*p)
                     for a in range((s*A0) % L, L*p, L))
        tail = 1 if L == 1 else e(h*s*A0*pow(p, -1, L), L)
        if k != kp:
            expect = tail * gauss(p, 2, kp-k) * char(p, 2, k-kp, h*pow(L, -1, p))
            same += 1
        else:
            expect = tail * (p * (h % p == 0) - 1)
            diag += 1
        close(actual, expect)

lifts = nonzero = cells = 0
for (u, r, up, rp), s, L, pp in product(((11, 29, 11, 31), (11, 29, 13, 29), (11, 29, 13, 31)),
                                       (17, 19, 23, 37), (1, 6, 12), (5, 7)):
    c, cp, p = u*r, up*rp, 5
    q = L*p*pp if pp != p else L*p
    assert gcd(q, c*cp) == 1
    unmatched = next(d for d in (u, r) if cp % d != 0)
    for alpha, ap in product((1, 7, 13, 17), (1, 6, 8, 11)):
        if gcd(alpha, c) != 1 or gcd(ap, cp) != 1:
            continue
        D = F(alpha, c)-F(ap, cp)
        theta = F(alpha*pow(s, -1, c), c)-F(ap*pow(s, -1, cp), cp)
        J = alpha*pow(c, -1, s)-ap*pow(cp, -1, s)
        shift = theta + F(J, s)-D/s
        assert shift.denominator == 1
        for h in (-q-7, -2, 0, 1, q+5):
            T = (h-q*int(shift))*s + q*J
            assert F(h, q)-theta == (T-q*D)/(q*s)
            assert (T-h*s) % q == 0
            assert (T-q*J) % s == 0
            assert h == (T-q*J)//s + q*int(shift)
            N = T*c*cp-q*(alpha*cp-ap*c)
            assert N % s == 0 and N % unmatched != 0
            lifts += 1
            nonzero += 1
            # One cell determines T modulo pp' when distinct, and only
            # the line z'=(e'/e)z can occur when the short primes coincide.
            ee, ep = 2, 3
            z, zp = ee*T % p, ep*T % pp
            a1, a2 = z*pow(ee, -1, p) % p, zp*pow(ep, -1, pp) % pp
            if p != pp:
                CRT = (a1 + p*((a2-a1)*pow(p, -1, pp) % pp)) % (p*pp)
                assert CRT == T % (p*pp)
            else:
                assert a1 == a2 == T % p
                assert (zp-ep*pow(ee, -1, p)*z) % p == 0
            cells += 1

frame = tuple(tuple(map(F, x)) for x in (
    (".25995", ".26005"), (".29989", ".300185"), (".199815", ".20006"),
    (".06245", ".0625"), (".5624", ".5625"), ("0", ".00262"),
))
rows = []
for n, r, ell, b, q, j in product(*frame):
    h, f, c0 = n+r+b+q-1, n-ell, n+r
    rows.append((
        b+h+j-n,           # distinct p, shared u (also same d0)
        b+h+j-r,           # distinct p, shared r
        h+2*j-n,           # same p, shared u
        h+2*j-r,           # same p, shared r
        2*h+b+j-c0,        # identical c trace
        h+f+2*j-n,         # same ell and p
        h-2*b, r-h, 2*ell-n,
    ))
maxima = tuple(max(row[i] for row in rows) for i in range(6))
minima = tuple(min(row[i] for row in rows) for i in range(6, 9))
assert maxima == tuple(map(F, ("-.009695", "-.04983", "-.069575", "-.10971", "-.124645", "-.00934")))
assert minima == tuple(map(F, (".05974", ".11495", ".13958")))
print("distinct-character CRT:", crt)
print("same marked prime, nonprincipal/diagonal:", same, diag)
print("reciprocity/divisibility/nonzero/cell checks:", lifts, nonzero, cells)
print("endpoint corners:", len(rows))
print("relative maxima:", " ".join(f"{float(x):.6f}" for x in maxima))
print("auxiliary minima:", " ".join(f"{float(x):.6f}" for x in minima))
