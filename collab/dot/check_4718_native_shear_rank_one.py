#!/usr/bin/env python3
"""Finite unit-shear/rank-one identity, row graph and exact independent corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

u,v,p,A=17,19,5,2
r=v*p
I=list(range(3,12))
Gs=list(range(1,p))
units_r=[y for y in range(r) if gcd(y,r)==1]
X=list(range(1,u))

def ebase(x,y):
    return F(((x+3*y)**2+5*x*y+13*y)%103)

def inv(a,m): return pow(a,-1,m)

unit_axes=[X,list(range(1,v)),list(range(1,p))]
def crty(a,b): return (a+(b-a)*inv(v,p)*v)%r
U={(x,a,b):ebase(x,crty(a,b)) for x,a,b in product(*unit_axes)}
for axis,aa in enumerate(unit_axes):
    new={}
    for k,w in U.items():
        obs=[U[k[:axis]+(j,)+k[axis+1:]] for j in aa]
        new[k]=w-sum(obs)/len(aa)
    U=new

def value(l,z):
    if gcd(z-l,r)>1:
        return F(0)
    yr=A*inv(z-l,r)%r
    return U[-A*inv(l,u)%u,yr%v,yr%p]

Z={u*inv(g,r)%r for g in Gs}
assert len(Z)==len(Gs)
M={l:[value(l,z) for z in range(r)] for l in I}
expected=F(0)
dropped=0
for l,g in product(I,Gs):
    d=u-l*g
    if gcd(d,r)>1:
        dropped+=1
        continue
    yr=A*g*inv(d,r)%r
    expected+=U[-A*inv(l,u)%u,yr%v,yr%p]
    assert (l+A*inv(yr,r))%r==u*inv(g,r)%r
assert dropped>0 and expected==sum(M[l][z] for l,z in product(I,Z))

J={l:sum(x*x for x in M[l]) for l in I}
trace=F(0)
for l,lp in product(I,repeat=2):
    trace+=sum(a*b for a,b in zip(M[l],M[lp]))**2
assert expected**4 <= (len(I)*len(Z))**2*trace
K=max(J.values())
graph=[(l,lp) for l,lp in product(I,repeat=2) if abs(l-lp)<=1 or not (l-lp)%p]
B=max(sum(a==l for a,b in graph) for l in I)
assert sum(sum(a*b for a,b in zip(M[l],M[lp]))**2
           for l,lp in graph)<=B*K*sum(J.values())
assert all(0<abs(lp-l)<v and (lp-l)%p for l,lp in product(I,repeat=2)
           if (l,lp) not in graph)
print("exact unit shear/rank-one identity, omitted nonunits and row graph: passed")

deltas=(266975,267177),(498325,498527),(61649,61851),(211499,215501),(0,1965)
corners=[]
for y,pi,eta,d,cj in product(*deltas):
    ell=d+cj
    rho=eta-cj
    sigma=pi+eta-ell
    hh=y+sigma+pi+eta-10**6
    m=2*hh-sigma
    corners.append((m,2*m+1000-ell,2*m+1000-10000,2*m+1000-rho))
assert tuple(max(x[i] for x in corners) for i in range(4))==(3989,-202521,-1022,-52873)
print("32 independent integer corners: passed")

