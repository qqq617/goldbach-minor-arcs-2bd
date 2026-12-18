#!/usr/bin/env python3
"""Finite shared-mode/character checks and exact joint cofactor corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, log
from cmath import exp

pact=(17,19,23)
pspec=(29,31,37,41)
counts=[0]*4

for q in (3,4,5,7,8,11):
    def chi(n):
        a=n%q
        if gcd(a,q)>1: return 0
        if q==4: return 1 if a==1 else -1
        if q==5: return [0,1,1j,-1j,-1][a]
        if q==8: return 1 if a in (1,7) else -1
        return 1 if pow(a,(q-1)//2,q)==1 else -1
    for r,p,pp,xi in product(pact,pspec,pspec,(-3,0,1,7)):
        if p==pp: continue
        n=p*pp
        u=chi(r*n)*exp(1j*xi*log(r*n/20**3))
        v=chi(r)*chi(n)*exp(1j*xi*log(r/20))*exp(1j*xi*log(n/20**2))
        assert abs(u-v)<3e-12
        counts[0]+=1
    for c,x in product(range(-15,16),range(-13,14)):
        if not c or not x: continue
        # An actual pair cap with exact true spectator gates. The
        # coefficients may be any bounded functions of these local slots.
        def A(r): return (r*c+x+3)%7-3
        def B(p): return (c+p*x)%9-4
        def C(p): return (c*x+p)%11-5
        explicit=sum(chi(r*p*pp)*A(r)*B(p)*C(pp)
                     for r,p,pp in product(pact,pspec,pspec)
                     if p!=pp and gcd(c,r*p*pp)==1)
        beta={}
        for p,pp in product(pspec,repeat=2):
            if p==pp or gcd(c,p*pp)!=1: continue
            n=p*pp
            beta.setdefault(n,[]).append(B(p)*C(pp))
        rsum=sum(chi(r)*A(r) for r in pact if gcd(c,r)==1)
        paired=rsum*sum(chi(n)*sum(vals) for n,vals in beta.items())
        assert paired==explicit
        assert all(len(vals)<=2 for vals in beta.values())
        assert sum(sum(v)**2 for v in beta.values())<=2*sum(t*t for v in beta.values() for t in v)
        counts[1]+=1
        counts[2]+=len(beta)
for S,W,B,H in product((500,1000,2000,6000),(60,140,320),(400,750,2500,5800),(20,45,80)):
    V=F(B,S)
    if V<1: continue
    for D,f,F0 in product(range(1,int(V)+1),range(1,14),range(2,18)):
        if f*D*F0>W: continue
        forward=F(D*D*f,W*W)*(S+F0*F0)*S*H
        trivial=F(D*D*f*F0*F0,W*W)*S*S
        if F0*F0>=S or (f<=F(S,H) and B*B<=H*W*W) or f>F(S,H):
            assert min(forward,trivial)<=2*S*H
        counts[3]+=1

mx={}
for z,s,q,g in product(*[(F(a),F(b)) for a,b in (
 ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),('0','.00275'))]):
    W=z-g
    E=q/2+s-z/2-F(1,4)
    vals={'full near-S linear':E-3*F('.2997')/4,
          'small f low conductor':2*F('.3277')-s/2-2*W,
          'true primes unit at w':W-s}
    for k,v in vals.items(): mx[k]=max(mx.get(k,F(-20)),v)
expected={'full near-S linear':'-.038315',
          'small f low conductor':'-.068945',
          'true primes unit at w':'-.009840'}
for k,v in expected.items(): assert mx[k]==F(v),(k,mx[k],F(v))
print("finite checks",counts)
print("exact corners",{k:float(v) for k,v in mx.items()})
