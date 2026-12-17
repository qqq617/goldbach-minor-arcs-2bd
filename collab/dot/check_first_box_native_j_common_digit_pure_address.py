#!/usr/bin/env python3
"""Exact finite reciprocity, band-separation, simultaneous-divisor and corner checks.
These checks do not prove the analytic norm estimates or the frozen theorem.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


pure = 0
for u, r, b, s, sp, alpha, a, ap in product(
        (101, 103), (131, 137), (5, 7), (139, 149), (139, 149),
        (1, 23, 211), (-6, -1, 1, 5), (-6, -1, 1, 5)):
    c = u*r
    D = a*sp-ap*s
    if D % b:
        continue
    if s == sp:
        # Since s is coprime to b, D divisible by b iff a-a' is.
        k, Q = (a-ap)//b, s
    else:
        k, Q = D//b, s*sp
    y = (b*alpha) % c
    lhs = F(-a*alpha*pow(c, -1, s), s) + F(ap*alpha*pow(c, -1, sp), sp)
    rhs = F(k*y*pow(Q, -1, c), c)-F(b*k*alpha, c*Q)
    assert (lhs-rhs).denominator == 1
    pure += 1


band = compat = 0
for s, L, p, pp, m in product((17, 19), (1, 6, 12), (5,), (5, 7), (-16, -8, -1, 0, 1, 8, 16)):
    q = L*lcm(p, pp)
    assert gcd(s, q) == 1
    for h in range(-q, q+1):
        d = F(h, q)-F(m, s)
        assert not d or abs(d) >= F(1, s*q)
        if not d:
            assert m == 0 and h % q == 0
        band += 1
for j, jp in product(range(1, 14), repeat=2):
    d, L = gcd(j, jp), lcm(j, jp)
    for t, e, ep in product(range(j), (1, 2, 3), (1, 2, 3)):
        if gcd(e, j) != 1 or gcd(ep, jp) != 1:
            continue
        nt = sum((t*e-tp*ep) % d == 0 for tp in range(jp))
        assert nt == jp//d and F(nt, L) == F(1, j)
        compat += 1


locks = 0
for u, d, s, r, b, e, A in product(
        (109, 113, 127, 137), (101, 103, 107), (139, 149, 151),
        (139, 149, 151), (5, 7), (11, 13), (1009, 1013, 1018)):
    ell = next((q for q in (3, 5, 7, 11, 13, 17) if (u-d) % q == 0), None)
    if ell is None or s == r:
        continue
    g = (u-d)//ell
    c, D = u*r, d*b*e
    assert gcd(D, c*s) == gcd(A*g, c*s) == 1
    alpha = (A*g*pow(D, -1, c)) % c
    au = (A*g*pow(D, -1, u)) % u
    m, rem = divmod(alpha-au, u)
    assert rem == 0 and 0 <= m < r
    zeta = (alpha*pow(c, -1, s)) % s
    zu = (au*pow(u, -1, s)) % s
    j, rem = divmod(m-zeta*r+zu, s)
    assert rem == 0
    Ja, rem = divmod(au-u*zu, s)
    assert rem == 0
    T0, rem = divmod(s*D*Ja-A*g, u)
    assert rem == 0 and (T0+s*D*j) % r == 0
    assert F(j)+F(zeta*r, s) == F(m+zu, s)
    for k in range(1, 13):
        tau = ((k*zeta+s//2) % s)-s//2
        if abs(tau) > 12:
            continue
        ast = (k*zeta-tau)//s
        assert k*zeta == ast*s+tau
        first = k*alpha-tau*c
        assert first % s == 0 and first != 0
        J = k*j+ast*r
        assert F(J) == k*(F(j)+F(zeta*r, s))-F(tau*r, s)
        N2 = k*T0+s*D*J
        assert N2 % r == 0 and N2 % s != 0
        assert (N2*u+k*A*g) % s == 0
        locks += 1


frame = tuple(tuple(map(F, x)) for x in (
    (".25995", ".26005"), (".29989", ".300185"), (".199815", ".20006"),
    (".06245", ".0625"), (".5624", ".5625"), ("0", ".00262"),
))
rows = []
for n, r, ell, b, q, j in product(*frame):
    h = n+r+b+q-1
    c0 = n+r
    rows.append((
        3*r+h-b-2*c0,
        b+h-r, h-r/2,
        3*h-F(5, 2)*r, 2*h-F(3, 2)*r,
        h-r, h-b-r/2, F(3, 2)*h-n,
        h+b+j-r,
        h+b+j-r+F(".045"),
        h+b+j-r+F(".030"),
    ))
maxima = tuple(max(row[i] for row in rows) for i in range(len(rows[0])))
assert maxima == tuple(map(F, (
    "-.09708", "-.05245", ".0351425", "-.1947575", "-.0798075",
    "-.11495", "-.0273575", ".0178025", "-.04983", "-.00483", "-.01983",
)))
cross = (maxima[7]+maxima[-1])/2
assert cross == F("-.00101375")
print("pure reciprocal squares:", pure)
print("band separation / tail compatibility:", band, compat)
print("simultaneous true s/r divisor lifts:", locks)
print("endpoint corners:", len(rows))
print("exact maxima:", " ".join(f"{float(x):.8f}" for x in maxima))
print("low-address true cross:", f"{float(cross):.8f}")
