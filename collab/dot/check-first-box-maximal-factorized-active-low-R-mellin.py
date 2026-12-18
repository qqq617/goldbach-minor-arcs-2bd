#!/usr/bin/env python3
"""Exact primitive Gauss, digit-line, amplitude corners; not an analytic proof."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm


@lru_cache(None)
def divisors(n):
    return tuple(d for d in range(1, n+1) if n % d == 0)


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
def cyclo(n):
    v = [-1] + [0]*(n-1) + [1]
    for d in divisors(n)[:-1]:
        q = cyclo(d)
        b = [0]*(len(v)-len(q)+1)
        for i in range(len(b)-1, -1, -1):
            z = v[i+len(q)-1]
            b[i] = z
            for j, a in enumerate(q):
                v[i+j] -= z*a
        assert not any(v)
        v = b
    return tuple(v)


def canon(v, n):
    w = v[:]
    q = cyclo(n)
    for i in range(len(w)-len(q), -1, -1):
        z = w[i+len(q)-1]
        for j, a in enumerate(q):
            w[i+j] -= z*a
    return tuple(w[:len(q)-1])


def all_chars(n):
    """Construct all Dirichlet characters via successive finite-subgroup extensions."""
    units = [j for j in range(n) if gcd(j, n) == 1]
    tot = len(units)
    H = {1 % n}
    chars = [{1 % n: 0}]
    for g in units:
        if g in H:
            continue
        a, index = g, 1
        while a not in H:
            a = a*g % n
            index += 1
        grows = []
        for chi in chars:
            for val in range(tot):
                if index*val % tot != chi[a]:
                    continue
                nxt = {}
                for h, phase in chi.items():
                    x = h
                    for k in range(index):
                        nxt[x] = (phase+k*val) % tot
                        x = x*g % n
                grows.append(nxt)
        chars = grows
        H = set(chars[0])
    assert len(chars) == tot and len(H) == tot
    return chars, tot


gauss_checks = 0
for R in (1, 4, 5, 8, 9, 12, 15, 16, 18, 20, 21, 24, 25, 27, 28, 36, 40, 45, 49, 60):
    chars, tot = all_chars(R)
    order = lcm(R, tot)
    for chi in chars:
        for q0 in divisors(R):
            red = {}
            for val, ev in chi.items():
                jj = val % q0
                if jj in red and red[jj] != ev:
                    break
                red[jj] = ev
            else:
                break
        k = R//q0
        lhs = [0]*order
        rhs = [0]*order
        for u, ph in chi.items():
            lhs[(u*(order//R)+ph*(order//tot)) % order] += 1
        if gcd(k, q0) == 1 and mu(k):
            for u, ph in red.items():
                rhs[(u*(order//q0)+(ph+red[k % q0])*(order//tot)) % order] += mu(k)
        assert canon(lhs, order) == canon(rhs, order)
        gauss_checks += 1

digit_checks, line_checks = 0, 0
for a,b,h,hp,g,e in product((2,3,5),(3,5,7),(-9,-6,-3,2,4,6,8),
                             (-9,-6,-3,2,4,6,8),(7,11,13,19),(2,6,21,30,35)):
    if a == b or gcd(a*b,g) != 1:
        continue
    d = gcd(h,hp)
    u,w = h//d,hp//d
    delta = gcd(a,w)*gcd(b,u)
    dh = gcd(a*h,b*hp)
    assert dh == d*delta and gcd(g,(a*h-b*hp)//dh) == gcd(g,a*u-b*w)
    assert gcd(e,dh) <= gcd(e,d)*delta
    digit_checks += 1
    s0,t0 = 43,47
    step = (a*h-b*hp)//dh
    period = g//gcd(step,g)
    prog = [k for k in range(-2*g,2*g) if (s0-t0+k*step)%g == 0]
    if prog:
        assert len(prog) == 4*g//period
        assert all(v-u == period for u,v in zip(prog,prog[1:]))
    line_checks += 1

injective_checks = 0
for a,b,s,t in product((2,3),(3,5),(47,53),(59,61)):
    if a == b:
        continue
    classes = {}
    for h,hp in product(range(-4,5), repeat=2):
        if not h or not hp:
            continue
        J = a*h*t-b*hp*s
        assert gcd(J,s*t) == 1 and J % (s*t) not in classes
        classes[J % (s*t)] = (h,hp)
        injective_checks += 1

X = [F(".14995"), F(".15005")]
Y = [F(".25995"), F(".26005")]
D = [F(".199815"), F(".200060")]
Q = [F(".5624"), F(".5625")]
a, delta, eta = F(".018"), F(".280"), F(".155")
assert delta + 3*F(".010") == 2*eta == F(".310")
rows = []
for x, y, d, q in product(X, Y, D, Q):
    n = x+y
    c = n+d
    f,h = c-q, c+q-1
    rows.append((a+f+2*y+h-3*c/2+eta,
                 a+f+2*h-c-y+eta, f+h-y, f-h, a+h-y))
assert tuple(map(max, zip(*rows))) == tuple(map(F, (
    "-.001820", "-.304230", "-.039730", "-.124800", "-.069390")))
print("nonprincipal, principal, line, long-digit, injective margins:",
      *map(str, map(max, zip(*rows))))
print(f"Passed {gauss_checks:,} Gauss sums, {digit_checks:,} digit factors, "
      f"{line_checks:,} line progressions, {injective_checks:,} injective records, "
      f"and {len(rows)} exact corners.")
