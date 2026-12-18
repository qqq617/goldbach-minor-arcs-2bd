#!/usr/bin/env python3
"""Exact local arithmetic and rational endpoints for the high-R-gcd cut."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def mu(n):
    p, sign = 2, 1
    while p*p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            sign *= -1
        p += 1
    return -sign if n > 1 else sign


@lru_cache(None)
def phi_poly(n):
    # Monic divisors of X^n-1, ascending coefficient order.
    f = [-1] + [0]*(n-1) + [1]
    for d in divisors(n)[:-1]:
        q = phi_poly(d)
        v = [0]*(len(f)-len(q)+1)
        for i in range(len(v)-1, -1, -1):
            lead = f[i+len(q)-1]
            v[i] = lead
            for j, z in enumerate(q):
                f[i+j] -= lead*z
        assert not any(f)
        f = v
    return tuple(f)


def reduce_polynomial(v, n):
    w = v[:]
    q = phi_poly(n)
    for i in range(len(w)-len(q), -1, -1):
        z = w[i+len(q)-1]
        for j, a in enumerate(q):
            w[i+j] -= z*a
    return tuple(w[:len(q)-1])


moebius_tests, reciprocal_tests = 0, 0
for R, Ag, J in product((4, 8, 18, 27, 36, 50, 81, 121),
                       (1, 2, 3, 4, 6, 9, 10, 11, 18), range(-15, 16)):
    d0 = gcd(R, Ag)
    R1 = R//d0
    e0 = gcd(R1, J)
    assert gcd(R, Ag*J) == d0*e0 and gcd(Ag//d0, R1) == 1
    for e in divisors(R1):
        got = sum(mu(k)*(J % (e*k) == 0) for k in divisors(R1//e))
        assert got == (e == e0)
        moebius_tests += 1
    for s, t, v, p in ((7, 13, 5, 17), (5, 17, 11, 13), (17, 19, 7, 23)):
        M = R*s*t
        if gcd(Ag*J, s*t) != 1 or gcd(v*p, M) != 1:
            continue
        Dstar = d0*e0
        cut = M//Dstar
        assert gcd(Ag*J//Dstar, cut) == 1
        assert (-(Ag*J)*pow(v*p, -1, M)
                +Dstar*(Ag*J//Dstar)*pow(v*p, -1, cut)) % M == 0
        reciprocal_tests += 1

# Complete an AP modulo genuinely non-squarefree M. m/d only
# invertible modulo the reduced period, not necessarily M.
ap_tests = 0
for M, m, w0 in product((9, 12, 18, 27, 50, 63, 100),
                         (2, 4, 8, 12, 18, 25, 45), (1, 5, 7, 13)):
    if gcd(w0, m) > 1:
        continue
    d = gcd(M, m)
    period = M//d
    inv = pow(m//d, -1, period) if period > 1 else 0
    for j in range(min(5, period)):
        c = 1  # Any primitive numerator has identical arithmetic.
        left = [0]*M
        right = [0]*M
        for r in range(period):
            w = w0+m*r
            if gcd(w, M) == 1:
                left[(c*pow(w, -1, M)+(M//period)*j*r) % M] += d
        for w in range(1, M):
            if gcd(w, M) != 1:
                continue
            for j0 in range(d):
                i = (c*pow(w, -1, M)+j*inv*(w-w0)+(M//d)*j0*(w-w0)) % M
                right[i] += 1
        assert reduce_polynomial(left, M) == reduce_polynomial(right, M)
        ap_tests += 1

line_tests = 0
for a, E, h, hp in product((2, 3, 5, 7), (2, 8, 9, 12, 49, 65, 77, 100),
                           (-5, -3, 2, 4, 5), (-5, -3, 2, 4, 5)):
    E_a = E//gcd(E, a)
    dh = gcd(h, hp)
    for s, t in product((11, 13, 17, 19), (23, 29, 31, 37)):
        J0 = h*t-hp*s
        assert J0
        assert (a*J0 % E == 0) == (J0 % lcm(dh, E_a) == 0)
        line_tests += 1

shift_tests = 0
for dhigh, h, hp, s0, t0 in product((2, 4, 5, 8, 15, 21, 35, 77),
    (-7, -5, 3, 4, 8), (-7, -5, 3, 4, 8), (13, 17), (19, 23)):
    dh = gcd(h, hp)
    delta = (h-hp)//dh
    period = dhigh//gcd(dhigh, delta)
    solutions = [k for k in range(-3*dhigh, 3*dhigh)
                 if (s0+k*h//dh-t0-k*hp//dh) % dhigh == 0]
    if solutions:
        assert len(solutions) == (6*dhigh)//period
        assert all(v-u == period for u, v in zip(solutions, solutions[1:]))
    shift_tests += 1

X = [F(".14995"), F(".15005")]
Y = [F(".25995"), F(".26005")]
D = [F(".199815"), F(".200060")]
Q = [F(".5624"), F(".5625")]
a, gamma = F(".018"), F(".280")
rows = []
for x, y, d, q in product(X, Y, D, Q):
    R_sc = x+d
    n = x+y
    f = n+d-q
    h = n+d+q-1
    rows.append((f+2*h+R_sc/2-x-F(3, 2)*gamma,
                 f+h-y, f+a+2*h-y-gamma, R_sc-gamma, n-2*y, f-h, f+h-y))
assert tuple(map(max, zip(*rows))) == tuple(map(F, (
    "-.002015", "-.039730", "-.129070", ".070110", "-.109900", "-.124800", "-.039730")))
print("distinct, same mark, extra diagonal, leftover R, full period gap:",
      *map(str, map(max, zip(*rows))))
print(f"Passed {moebius_tests:,} Möbius, {reciprocal_tests:,} reduced phase, "
      f"{ap_tests:,} AP coefficients, {line_tests:,} lines, {shift_tests:,} line shifts, {len(rows)} corners.")
