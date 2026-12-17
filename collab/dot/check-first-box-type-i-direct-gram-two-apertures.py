#!/usr/bin/env python3
"""Finite Fourier identities and exact exponents for the two-aperture appendix."""
from fractions import Fraction as F
from itertools import product
from random import Random


def red(poly):
    """Evaluate symbolically in Z[X]/(1+...+X^(p-1))."""
    return tuple(t-poly[-1] for t in poly[:-1])


def add(a,b,sign=1):
    return [x+sign*y for x,y in zip(a,b)]


def channel(d,R,j0,C,B,D):
    result = [0]*d
    pair = [((b*(v-R))%d,pow(v,-1,d)) for b in B for v in range(1,d)]
    for shift,iv in pair:
        for delta in D:
            result[(shift+j0*delta*iv)%d] += C[delta]
    return result


def predicted_full_b(d,R,j0,C,D):
    p = [0]*d
    if R:
        inv = pow(R,-1,d)
        for delta in D:
            p[j0*delta*inv%d] += d*C[delta]
    return p


rng = Random(0xA93E)
projections = unions = axes = 0
for d in (3,5,7,11,13,17,19):
    A = range(d)
    for b,delta in product(A,repeat=2):
        if b and delta:
            continue
        ran = (-1 if b or delta else d-1)
        assert red(channel(d,0,1,[1]*d,[b],[delta])) == red([ran]+[0]*(d-1))
        axes += 1
    for _ in range(24):
        B = [b for b in A if rng.randrange(2)==0]
        D = [delta for delta in A if rng.randrange(2)==0]
        C0 = [rng.randrange(-6,7) for z in A]
        C = [sum(C0[z]*C0[(z-delta)%d] for z in A) for delta in A]
        assert all(abs(c)<=C[0] for c in C)
        j0 = rng.randrange(1,d)
        for R in A:
            full = channel(d,R,j0,C,A,D)
            assert red(full) == red(predicted_full_b(d,R,j0,C,D))
            projections += 1
            u = add(channel(d,R,j0,C,B,A), full)
            u = add(u, channel(d,R,j0,C,B,D), -1)
            Bc,Dc = set(A)-set(B),set(A)-set(D)
            comp = add(channel(d,R,j0,C,A,A),channel(d,R,j0,C,Bc,Dc),-1)
            assert u == comp
            unions += 1

products = 0
for d in range(3,56,2):
    v = d//2
    for T0 in range(1,65):
        n = sum(1 for b,delta in product(range(-v,v+1),repeat=2)
                if 0<abs(b*delta)<=T0)
        assert n == 4*sum(min(v,T0//k) for k in range(1,min(v,T0)+1))
        products += 1

ff = lambda x: tuple(map(F,x))
maxima = [F(-8)]*5
threshold = F(3)
corners = 0
for q,n,p in product(ff((".5624",".5625")),ff((".28995",".29005")),
                     ff((".262265",".26306"))):
    h,f = 2*q+n-p-1,n-p
    for w in (F(0),f):
        z = h-p-w
        values = (z+F(".105"), z, z+F(".105")-n,
                  z+F(".210")-n/2, z+F(".254")-n/2)
        maxima = [max(a,b) for a,b in zip(maxima,values)]
        threshold = min(threshold,n/2-z)
        corners += 1
assert maxima == list(ff(("-.004480","-.109480","-.294530",
                          "-.044505","-.000505"))), maxima
assert threshold == F(".254505")
print("projectors",projections,"unions",unions,"single/double zero",axes,
      "centered product counts",products)
print("corners",corners,"maxima",list(map(float,maxima)),
      "nonzero product ceiling",float(threshold))
