#!/usr/bin/env python3
"""Finite exact spectral sign, g-coprime CRT twist and 47.18 scale gates."""
from cmath import exp,pi
from fractions import Fraction as F
from itertools import product
from math import gcd

def e(n,m): return exp(2j*pi*(n%m)/m)
def inv(n,m): return pow(n,-1,m)
def S(m,a,n,g=1,b=0):
    return sum(e(m*x+a*inv(x,n),n) for x in range(n)
               if gcd(x,n)==1 and x%g==b%g)

u,r,g,Q,A,kappa=7,5*11,3,13*17,2,19
c=u*r
eta=kappa*inv(Q,c)
F0={t:(2*t*t+11*t)%17-8 for t in range(c) if gcd(t,c)==1}
ls=range(1,5)
gs=range(1,pow(g,1)+1)
gs=[b for b in gs if gcd(b,c)==1]
direct=sum(F0.get((l-u*inv(g1,c))%c,0) for l,g1 in product(ls,gs))
spectral=0j
for m in range(c):
    Kl=sum(f*e(m*t,c) for t,f in F0.items())
    Lh=sum(e(-m*l,c) for l in ls)
    B=sum(e(m*inv(g1,r),r) for g1 in gs)
    spectral+=Kl*Lh*B/c
assert abs(spectral-direct)<1e-8
for m in (0,1,2,3,7,17,149,511):
    one=S(m,-A*eta,c)*e(-m*u*inv(c,g),g)
    two=S(m,-A*kappa*g*g*inv(Q,c*g),c*g,g,-u)
    tri=S(m*Q,-A*kappa*g*g,c*g*Q,g,-u) # μ(Q)=+1
    assert abs(one-two)<1e-8 and abs(two-tri)<1e-8
print("finite additive sign and both CRT embeddings: passed")

corners=((266975,267177),(498325,498527),(61649,61851),
         (211499,215501),(0,1965))
out=[]
for y,pi0,eta0,d,j in product(*corners):
    q=pi0+eta0;l=d+j;s=q-l;h=y+s+q-10**6;f=y-l
    out.append((6*f-s,2*h-s,f))
assert max(a for a,b,c in out)==-14407
assert F(max(b for a,b,c in out),2*10**6)-5*F(".00042")==F("-.0001055")
assert F(max(b for a,b,c in out),2*10**6)-F(".005")/2==F("-.0005055")
assert min(c for a,b,c in out)==49509
print("32 independent integer corners: passed")


# CRT local corrections after physical UNIT means, including κ nonunit.
for eta in (1,5,7,11,17):
    for m in (1,2,3,17):
        if not gcd(m,c)==1:
            continue
        projected=0j
        for t in range(c):
            if gcd(t,c)>1:
                continue
            vloc=1+0j
            for p0 in (5,7,11):
                if eta%p0==0:
                    vloc=0j
                    break
                vloc*=e(-A*eta*inv(c//p0,p0)*inv(t,p0),p0)+1/(p0-1)
            projected+=e(m*t,c)*vloc
        expect=1+0j if gcd(eta,c)==1 else 0j
        for p0 in (5,7,11):
            a0=inv(c//p0,p0)
            expect*=S(m*a0,-A*eta*a0,p0)-1/(p0-1)
        assert abs(projected-expect)<1e-8
print("physical-unit primitive Kloosterman factors: passed")


# Exact discrete nonunit-shift projector: use arbitrary integer frequency window.
Fr=[((2*t*t+11*t)%17-8) if gcd(t,c)==1 else 0 for t in range(c)]
mwin=range(-19,20)
for b in (5,7,11,5*7):
    direct=0j
    for j in range(b):
        for m in mwin:
            phi=sum(ft*e((m+j*c//b)*t,c) for t,ft in enumerate(Fr))
            direct+=abs(phi)**2/b
    corr=0j
    for n in range(0,c,b):
        fn=sum(Fr[t]*Fr[(t+n)%c] for t in range(c))
        what=sum(e(-m*n,c) for m in mwin)
        corr+=fn*what
    assert abs(direct-corr)<1e-5

for p0 in (5,7,11):
    for n in range(1,p0):
        for aa in range(1,p0):
            for bb in range(1,p0):
                nb=inv(n,p0)
                L=sum(e(aa*inv(t,p0)-bb*inv(t+n,p0),p0)
                      for t in range(1,p0) if (t+n)%p0)
                R=e(-(aa+bb)*nb,p0)*(S(bb*nb,aa*nb,p0)-e((aa+bb)*nb,p0))
                assert abs(L-R)<1e-10
print("positivity projector and local two-pole formula: passed")
