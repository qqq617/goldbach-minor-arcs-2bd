#!/usr/bin/env python3
"""Finite checks for FirstBoxPooledRightGCauchy.md; not an analytic proof."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

A = 18480
D = (17, 19, 23, 29)
RS = (43, 47, 53)
PS = (59, 61, 67, 71, 73)
G = range(1, 5)
LS = range(1, 8)
US = range(18, 43)

def inv(a, q):
    return pow(a, -1, q)

orig = set()
for u, r, ell, g, j in product(US, RS, LS, G, G):
    d, dp = u-g*ell, u-j*ell
    if g != j and d in D and dp in D:
        orig.add((u, r, ell, g, j, d, dp))

back = set()
buckets = {}
short = exceptional = phases = 0
max_num = max(G)*max(D)
for r, ell, h, dp, j in product(RS, LS, range(-3,4), D, G):
    g, u, d = j+h, dp+j*ell, dp-h*ell
    if h == 0 or g not in G or u not in US or d not in D:
        continue
    back.add((u,r,ell,g,j,d,dp))
    c = u*r
    for role, gp, den in ((0,g,d),(1,j,dp)):
        x = A * gp * inv(den,c) % c
        t = gcd(A,u)
        assert gcd(x,c) == t and x % r != 0
        if c//t > max_num:
            short += 1
            key = (h,role,r,c,x)
            source = (gp,den,ell)
            assert buckets.setdefault(key,source) == source
            assert gcd(A//t,c//t) == 1
        else:
            exceptional += 1
            assert t > c//max_num
        if role == 0:
            for p,q,a,b in product(PS,PS,(1,-2),(2,-1)):
                x2 = A*j*inv(dp,c)%c
                old = A*(g*a*inv(d*p,c) - j*b*inv(dp*q,c))%c
                new = (a*x*inv(p,c) - b*x2*inv(q,c))%c
                assert old == new
                phases += 1
assert back == orig
assert short and exceptional

pairs = tuple(combinations(range(4),2))
union_cases = 0
for lab in product(range(5),repeat=4):
    flags = [int(lab[i] == lab[j]) for i,j in pairs]
    alternating = sum((-1)**(len(sub)+1)
                      for k in range(1,7) for sub in combinations(range(6),k)
                      if all(flags[i] for i in sub))
    assert alternating == int(len(set(lab))<4)
    union_cases += 1

nu_range = F(".28995"),F(".29005")
s_range = F(".29989"),F(".300185")
q_range = F(".5624"),F(".5625")
E = []
for nu,s,q in product(nu_range,s_range,q_range):
    f = nu+s-q
    h = nu+s+q-1
    pp = nu-f
    assert nu+f-s > 0                    # exceptional u-box is at least unit
    W0 = 2*nu+5*s+2*f
    assert W0 == 2*(2*nu+3*s+f)-(f+nu+pp+s)
    assert (f+nu+5*s+2*h)-W0 == s+3*q-2
    assert (2*nu+2*f+4*s)-W0 == -s
    assert (2*nu+s+2*f+3*s+h)-W0 == h-s
    E.append((s+3*q-2,-s,h-s))
worst = tuple(max(v[i] for v in E) for i in range(3))
assert worst == (F("-.012315"),F("-.29989"),F("-.14745"))
print(f"{len(orig)} regrouped positions, {short} small-conductor images, "
      f"{exceptional} divisor-exception images, {phases} CRT atoms, "
      f"{union_cases} repeated-flag patterns, worst {worst}")
