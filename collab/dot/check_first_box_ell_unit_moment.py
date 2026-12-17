#!/usr/bin/env python3
"""Finite exact arithmetic for the factored ell unit-moment upgrade.
Neither #522 nor its analytic application is formally verified here.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

def pars(c): return (F(c[0]), F(c[1]))

z, s, q = map(pars, ((".28995", ".29005"),
                      (".29989", ".300185"), (".5624", ".5625")))
corners = list(product(z, s, q))
h = lambda z, s, q: z+s+q-1
f = lambda z, s, q: z+s-q
def maximum(fun): return max(fun(*c) for c in corners)
tests = {
    "primitive fourth surplus": (lambda z,s,q: s+h(z,s,q)-2*z, "-.12708"),
    "relative K exponent (K/S)": (lambda z,s,q: h(z,s,q)-s, "-.14745"),
    "K below S^(3/4)": (lambda z,s,q: h(z,s,q)-3*s/4, "-.07240375"),
    "SK below NS": (lambda z,s,q: h(z,s,q)-z, "-.137315"),
    "NS below S^3": (lambda z,s,q: z-2*s, "-.30973"),
    "short shift below P": (lambda z,s,q: F(".2291")-(q-s), "-.033115"),
    "short shift below both d,p": (lambda z,s,q: F(".2291")-min(z,s), "-.06085"),
    "short windows do not meet at maximal tag": (lambda z,s,q: s-q+F(".10"), "-.162215"),
    "new squared relative debt": (lambda z,s,q: 2*h(z,s,q)-s, ".005285"),
    "actual tags .0054": (lambda z,s,q: h(z,s,q)-s/2-F(".0027"), "-.0000575"),
    "linear high response .0007": (lambda z,s,q: h(z,s,q)-s/2-F(".0028"), "-.0001575"),
    "quadratic shift .2291": (lambda z,s,q: f(z,s,q)+h(z,s,q)-(z+s)/2+F(".11455"), "-.0000975"),
}
for name, (fun, expected) in tests.items():
    got = maximum(fun)
    assert got == F(expected), (name, got, expected)
    print(f"{name}: {float(got):+.8f}")

def inv(a,m): return pow(a,-1,m)

unit_checks = n_phase = n_orthog = 0
for d,p,A in [(5,8,3), (7,12,5), (11,18,5), (13,25,7), (13,21,23)]:
    j=d*p
    assert gcd(A,j)==gcd(d,p)==1
    U=[x for x in range(j) if gcd(x,j)==1]
    assert sorted(A*inv(x,j)%j for x in U)==U
    unit_checks += len(U)
    primes = [r for r in (7,11,13,17,19,23) if gcd(r,j)==1]
    for x,r,rr,b,bb in product(U,primes,primes,(-2,-1,1,2),(-2,-1,1,2)):
        X=A*inv(x,j)
        B=b*rr-bb*r
        assert (-X*B*inv(r*rr,j)-(-b*X*inv(r,j)+bb*X*inv(rr,j)))%j==0
        n_phase+=1
    # Exact group-ring model for the orthogonality step in Parseval.
    # For x != xp the histogram is uniform on a nontrivial subgroup;
    # its primitive-root evaluation is zero by the geometric series.
    for x,xp in product(U,U):
        dx=(x-xp)%j
        hst={}
        for v in range(j):
            u=(v*dx)%j
            hst[u]=hst.get(u,0)+1
        a=gcd(dx,j)
        assert hst=={k:a for k in range(0,j,a)}
        assert (len(hst)==1)==(x==xp)
        n_orthog+=1
print(f"{unit_checks} units, {n_phase} paired phases, {n_orthog} exact orthogonality rows")
