#!/usr/bin/env python3
"""Finite algebra checks and exact parameter corners for the smooth high-content dyad."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod


def ensure(a, b):
    assert abs(a - b) < 3e-8, (a, b)


def e(a, w):
    return exp(2j*pi*(a % w)/w)


def mu_squarefree(h, ps):
    return (-1)**sum(h % p == 0 for p in ps)


def divisors_ps(ps):
    return [prod(c) for k in range(len(ps)+1) for c in combinations(ps, k)]


def all_characters(w):
    units = [x for x in range(w) if gcd(x, w) == 1]
    # Small unit groups for audit: use a finite product presentation, not
    # a cyclicity assumption on the composite w.
    def expand(gens, reps):
        if len(reps) == len(units):
            for dual in product(*(range(o) for _, o in gens)):
                yield {x: exp(2j*pi*sum(F(a*b,o) for a,b,(_,o) in zip(v,dual,gens)))
                       for x,v in reps.items()}
            return
        for h in units:
            if h in reps:
                continue
            powers = [1]
            while len(powers) <= len(units):
                t = powers[-1]*h % w
                if t in reps:
                    break
                powers.append(t)
            if t != 1:
                continue
            rnew={x*v % w:old+(k,) for x,old in reps.items() for k,v in enumerate(powers)}
            if len(rnew) == len(powers)*len(reps):
                yield from expand(gens+[(h,len(powers))],rnew)
                return
        raise AssertionError(w)
    return units, list(expand([], {1:()}))


checks = [0] * 6
r, rp, p, pp = ps = (11,13,17,19)
m=prod(ps)
for d in range(1, 1000):
    assert sum(mu_squarefree(h,ps) for h in divisors_ps(ps) if d % h == 0) == (gcd(d,m)==1)
    checks[0]+=1
for a, D, d in product(range(-20,21), range(-20,21), range(1,22)):
    if not a or not D or gcd(a,D)!=1 or gcd(D,m)!=1:
        continue
    if gcd(d,m)==1:
        for s in ps[1:]:
            assert (r*(d*a)*pow((d*D)%s,-1,s)-r*a*pow(D%s,-1,s))%s==0
        checks[1]+=1
    for digit in range(-10, 11):
        assert r*a-digit*D != 0
        checks[2]+=1
for w in (5,8,9,10,12,14,15,16,21,25,27,35):
    U, chars = all_characters(w)
    assert len(U)==len(chars)
    P={x: F((x*x+13*x+5)%43,41) for x in U}
    PP=sum(v*v for v in P.values())
    for a in range(-w,w+1):
        g=[sum(e(a*z,w)*ch[z].conjugate() for z in U)/len(U) for ch in chars]
        l=[sum(P[x]*ch[x] for x in U)/w for ch in chars]
        ensure(sum(abs(z)**2 for z in g),1)
        ensure(sum(abs(z)**2 for z in l),len(U)*PP/w**2)
        for t in U:
            inv=pow(t,-1,w)
            left=sum(P[x]*e(a*x*inv,w) for x in U)/w
            right=sum(h*k*ch[t].conjugate() for h,k,ch in zip(g,l,chars))
            ensure(left,right)
            checks[3]+=1
    for D in range(-w+1,w):
        if D:
            for t in U:
                ensure(sum(sum(P[x]*e(d*D*x*pow(t,-1,w),w) for x in U)/w
                           for d in range(w)),0)
                checks[4]+=1
    if gcd(m,w)==1:
        for h in divisors_ps(ps):
            for v,D in product(range(1,8),range(-6,7)):
                assert (h*v*D*pow(m,-1,w)-v*D*pow(m//h,-1,w))%w==0
                checks[5]+=1

mx=[F(-1),F(-1),F(-1)]
for z,s,q,b,g in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('0','.0054'),('0','.00275'))]):
    Kmin=s/2
    H=z+q+s-1
    J0=z+s-q
    Dmax=b+2*s+H
    Dx=Dmax-F('.4752')
    W=z-g
    relative=2*b+2*s+J0/2-Kmin-F('.4752')
    vals=(relative,Dx,Dx-W)
    mx=[max(a,b) for a,b in zip(mx, vals)]
assert mx == [F('-.000205'),F('.283305'),F('-.003995')], mx
print('finite checks:',checks)
print('relative squared, primitive aperture, ratio to W:',[float(t) for t in mx])
