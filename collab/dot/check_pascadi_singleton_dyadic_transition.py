#!/usr/bin/env python3
"""Finite rational and exponent audit for the dyadic singleton transition note."""
from fractions import Fraction as Q
from math import factorial, pi
from cmath import exp

# Explicit dyadic shells, with n1=gu1, n2=gg2u2. The test concerns the
# separated arch and does not claim any finite spectral estimate.
checks = 0
for G in (1, 3, 7):
    for D in (1, 5, 11):
        for g in range(G+1, 2*G+1):
            for g2 in (1, 2, 3):
                for u1 in (11, 19):
                    for u2 in (11, 13):
                        n1, n2 = g*u1, g*g2*u2
                        N = Q(min(n1, n2))
                        for L in (5, 8):
                            for l2 in range(L+1, 2*L+1):
                                for d in (-2*D, -(D+1), D+1, 2*D):
                                    for theta in (-9, -1, 1, 7):
                                        tau = Q(-4*theta*D*G, N*N*L)
                                        x = (Q(d, 2*D), Q(g, 2*G),
                                             N/n1, N/n2, Q(L,l2))
                                        arg = tau
                                        for xi in x:
                                            assert abs(xi) <= 1
                                            arg *= xi
                                        assert arg == Q(-theta*d, g*g2*u1*u2*l2)
                                        t = 2j*pi*float(arg)
                                        poly = sum(t**j/factorial(j) for j in range(15))
                                        # Here |arg| is small; used only as a numerical sign check.
                                        assert abs(exp(t)-poly) < 1e-13
                                        checks += 1

# Checking piecewise-linear inequalities at endpoints and the unique
# kink suffices for the entire interval 0 <= log_X |theta| <= 2.
# A bounded multiplier K outside X^2 affects constants, not exponents.
for t in (Q(0), Q(4,3), Q(2)):
    l = min(Q(1,6), Q(1,4)-t/16)
    assert Q(1,8) <= l <= Q(1,6)
    exponents = (-l/2, -Q(1,4)-l/4, -3*l/4,
                 l-Q(1,4), t/16+l/2-Q(1,4), l/8-Q(1,8))
    assert max(exponents) == -l/2
    assert -l/2 == max(-Q(1,12),t/32-Q(1,8))

# Dividing both N and theta by s preserves the transition ratio, and
# the three positive summands inside the last eighth root decrease.
for M,N,L,theta in ((1001,101,8,8181), (666,333,17,-777), (100,100,8,10000)):
    for s in range(1,51):
        a,b = Q(N,s), Q(theta,s)
        assert abs(b)/(M*a) == Q(abs(theta),M*N)
        assert a**12 <= N**12
        assert abs(b)*a**9*M**3/Q(L**8) <= abs(theta)*N**9*M**3/Q(L**8)
        assert a**8*M**6/Q(L**14) <= N**8*M**6/Q(L**14)
print(f"{checks} exact arch checks; rational endpoint and gcd-split checks passed")
