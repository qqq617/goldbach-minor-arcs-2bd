#!/usr/bin/env python3
"""Exact finite and rational-exponent checks for the Type I right-strip reductions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from random import Random


def newton_and_color():
    rng = Random(47831)
    nnew = nc = 0
    for size in range(1, 7):
        for _ in range(40):
            z = [rng.randrange(-9, 10) for _ in range(size)]
            t = sum(z)
            b = sum(a*a for a in z)
            e4 = sum(prod(z[i] for i in ids) for ids in product(range(size), repeat=4)
                     if len(set(ids)) == 4)
            assert e4 == t**4 - 6*t*t*b + 3*b*b + 8*t*sum(a**3 for a in z) - 6*sum(a**4 for a in z)
            assert t**4 <= 2*e4 + 126*b*b
            nnew += 1
    size = 5
    paint = list(product(range(4), repeat=size))
    for ids in product(range(size), repeat=4):
        hits = sum(all(c[i] == j for j,i in enumerate(ids)) for c in paint)
        assert hits == (4**(size-4) if len(set(ids)) == 4 else 0)
        nc += 1
    return nnew,nc


def cycles_and_locks():
    signs = (1,-1,-1,1)
    ncyc = nlock = nrat = 0
    rng = Random(72983)
    for r in range(2, 16):
        vals = [[rng.randrange(5) for j in range(r)] for i in range(4)]
        budget = prod(sum(x*x for x in row) for row in vals)
        lpairs = list(product(range(r), repeat=3))
        data = [((a,b,c,(-a+b+c)%r), a-b) for a,b,c in lpairs]
        for i in range(4):
            for j in range(i+1,4):
                e = sum(prod(vals[k][v[k]] for k in range(4))
                        for v,mu in data if v[i] == v[j])
                assert e*e <= budget
                ncyc += 1
        for v,mu in data:
            assert sum(s*x for s,x in zip(signs,v)) % r == 0
            assert (mu % r == 0) == (v[0] == v[1] and v[2] == v[3])
            assert (len(set(v)) == 4) == (mu % r != 0 and
                    v[0] != v[2] and v[0] != v[3] and v[1] != v[2])
        for s,t in product(range(5,12),repeat=2):
            if gcd(s*t,r) > 1:
                continue
            for i,j in product(range(-4,5), repeat=2):
                assert ((i*pow(s,-1,r)+j*pow(t,-1,r)) % r == 0) == ((i*t+j*s)%r == 0)
                nlock += 1
            gs = gcd(s,t)
            actual = [(i,j) for i,j in product(range(-4,5), repeat=2) if i*t+j*s == 0]
            assert actual == [(k*(s//gs),-k*(t//gs))
                              for k in range(-4,5) if max(abs(k*(s//gs)), abs(k*(t//gs)))<=4]
    # Artificial prime, above every possible numerator. Check exactly,
    # using rational arithmetic rather than evaluating complex sums.
    c = 1_000_003
    ds = [(s,h) for s in range(4,8) for h in (-3,-2,-1,1,2,3)]
    inv = {(s,h): h*pow(s,-1,c) for s,h in ds}
    freq = {(s,h): F(h,s) for s,h in ds}
    for legs in product(ds, repeat=4):
        assert (sum(s*inv[p] for s,p in zip(signs,legs))%c == 0) == (
                sum((s*freq[p] for s,p in zip(signs,legs)),F(0)) == 0)
        nrat += 1
    return ncyc,nlock,nrat


def corners():
    ans = [F(-1),F(-1)]
    count = 0
    for q,n,p,b in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                          map(F,(".262265",".26306")),(0,1)):
        sigma,f=q-p,n-p
        h=2*q+f-1
        w=b*f
        e0=h-(sigma+f)/2-2*w
        e1=e0+(w+2*h-sigma)/2
        ans=[max(ans[0],e0),max(ans[1],e1)]
        count+=1
    assert ans == [F("-.011225"),F("-.0085575")]
    return count, tuple(ans)


if __name__ == "__main__":
    print("Newton, color =",newton_and_color())
    print("cycle bounds, locks, rational equalities =",cycles_and_locks())
    print("compound exponent corners =",corners())
