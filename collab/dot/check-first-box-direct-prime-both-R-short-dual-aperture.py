#!/usr/bin/env python3
"""Exact corner, integer aperture and CRT checks; Weil bound remains analytic."""
from cmath import exp
from fractions import Fraction as Q
from itertools import product
from math import gcd, pi

P = Q(".018")
cut = Q(".027")
corners = product(
    map(Q, (".14995", ".15005")),
    map(Q, (".25995", ".26005")),
    map(Q, (".199815", ".20006")),
    map(Q, (".5624", ".5625"))
)
worst = (Q(-10), Q(-10))
for x,y,d,q in corners:
    c = x+y+d
    f = c-q
    h = c+q-1
    r = x+d
    G = f-P
    V = y-h
    K = P+h+y
    target = 2*c+y-G
    common = G+c+2*(P+V)+K+2*(h-y)-target
    terms = (common+r-cut, common+c/2)
    assert terms == (2*f+P+h-y-cut, 2*f+P+h-c/2)
    worst = tuple(max(a,b) for a,b in zip(worst, terms))
assert worst == (Q("-.000970"), Q("-.019000"))

integer_checks = 0
for c in (13, 16, 21, 24, 35, 49, 77, 105):
    for Ag in range(3, 26):
        if gcd(Ag,c) != 1:
            continue
        for rr in (range(2, c//4+3), range(c-4,c+3), range(3*c+1,3*c+c//2)):
            for nn in (range(-8,-1), range(-4,4), range(0,7), range(c-3,c+4)):
                direct = [(r,n) for r in rr for n in nn if (r*n+Ag)%c == 0]
                inv = [(r,n) for r in rr if gcd(r,c)==1 for n in nn
                       if n%c == (-Ag*pow(r,-1,c))%c]
                assert direct == inv and len(inv) <= len(rr)
                for r,n in direct:
                    m = (r*n+Ag)//c
                    assert m*c-Ag == r*n and n != 0
                    assert gcd(n,c)==gcd(r,c)==1
                    for a,j in ((1,0),(1,-2),(1,3),(11,2)):
                        if gcd(a,c)!=1:
                            continue
                        assert (a*r*n+c*r*j)%c == (-a*Ag)%c !=0
                integer_checks += 1

# Direct finite transform on actual unit pairs, including the two axes.
def e(t,c):
    return exp(2j*pi*(t%c)/c)
fourier_checks = 0
for c,B in ((16,3),(21,2),(24,5),(35,3),(49,5)):
    u = [r for r in range(c) if gcd(r,c)==1]
    for I,J in ((range(-4,5),range(2,10)),(range(c-5,c+2),range(-c//2,1))):
        ih = [sum(e(-k*r,c) for r in I) for k in range(c)]
        jh = [sum(e(-l*n,c) for n in J) for l in range(c)]
        total = sum(ih[k]*jh[l]*sum(e(k*r+l*B*pow(r,-1,c),c) for r in u)
                    for k,l in product(range(c),repeat=2))/c**2
        true = sum((r*n-B)%c==0 for r in I for n in J)
        assert abs(total-true) < 1e-9
        fourier_checks += 1
print("closed-frame maxima:", *(f"{float(t):+.6f}" for t in worst))
print("records:", integer_checks, "integer aperture/CRT,", fourier_checks, "finite transforms")
