#!/usr/bin/env python3
"""Exact missing-factor gates and rational endpoint checks; not a proof of GRH."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import gcd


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


def divisors(n):
    return [d for d in range(1,n+1) if n % d == 0]


d0_tests, mask_tests, shared_u_tests = 0, 0, 0
for D1, Ag, J, px in product(range(1,45), (1,2,4,8,15,36), range(-20,21), (11,13,17)):
    if J == 0 or gcd(px, D1*Ag*J) != 1:
        continue
    d0 = gcd(D1, Ag)
    e = gcd(D1//d0, J)
    assert gcd(px*D1, Ag*J) == d0*e
    assert gcd(J//e, px*(D1//(d0*e))) == 1
    for Q in divisors(D1//(d0*e)):
        delta = D1//(d0*e*Q)
        exact_d0 = gcd(e*Q*delta,Ag//d0) == 1
        exact_e = gcd(px*Q,J//e) == 1 and gcd(delta,J//e) == 1
        assert exact_d0 and exact_e
        d0_tests += 1

@lru_cache(None)
def ratio_phi(n):
    return F(n, sum(gcd(r,n) == 1 for r in range(n)))


for d,p,q in ((11,13,131),(13,11,131),(17,19,211)):
    cap = min(d*d,p*p,d*p,q)-1
    for delta,r in product(range(1,cap+1),range(1,100)):
        assert delta < q and not (delta % d == delta % p == 0)
        base, removed = F(0), F(0)
        for u in divisors(gcd(delta,r)):
            if not mu(u):
                continue
            z = delta//u
            if gcd(u,z) == 1:
                base += mu(u)*mu(u)*mu(z)*ratio_phi(u)*ratio_phi(z)
            for bad in (d,p):
                if delta % bad:
                    continue
                if u % bad:
                    z1 = delta//(u*bad)
                    assert z1 < bad
                    if gcd(z1,u*bad) == 1:
                        removed += (-mu(u)*mu(u)*mu(z1) *
                                    ratio_phi(u)*ratio_phi(bad)*ratio_phi(z1))
                elif gcd(u,z) == 1:
                    removed += mu(u)*mu(u)*mu(z)*ratio_phi(u)*ratio_phi(z)
                    shared_u_tests += 1
        assert base-removed == (mu(delta)*ratio_phi(delta) *
                                (gcd(delta,r*d*p*q) == 1))
        mask_tests += 1

X = [F(".14995"), F(".15005")]
Y = [F(".25995"), F(".26005")]
D = [F(".199815"), F(".200060")]
Qgeom = [F(".5624"), F(".5625")]
a, cut = F(".018"), F(".030")
rows = []
for x,y,d,q in product(X,Y,D,Qgeom):
    n=x+y
    c=n+d
    f,h=c-q,c+q-1
    rows.append((a+f+3*x/2+2*y+h-3*c/2-d/2+cut,
                 a+f+3*x/2+2*h-c-y-d/2+cut,
                 f+h-y, f-h, d-2*x, d-y, d-(x+d)))
assert tuple(map(max, zip(*rows))) == tuple(map(F, (
    "-.001775", "-.304185", "-.039730", "-.124800",
    "-.099840", "-.059890", "-.149950")))
print("nonprincipal / principal / weighted-line / short-digit / moving gates:",
      *map(str, map(max, zip(*rows))))
print(f"Passed {d0_tests:,} exact gcd blocks, {mask_tests:,} moving masks, "
      f"{shared_u_tests:,} shared-prime u events, and {len(rows)} corners.")
