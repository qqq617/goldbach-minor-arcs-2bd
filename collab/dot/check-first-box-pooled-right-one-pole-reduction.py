#!/usr/bin/env python3
"""Exact rational phase, subgroup projection, and two-level origin checks."""
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,prod

def inv(a,q):
    return pow(a,-1,q) if q>1 else 0
def crt(a,m,b,n):
    return (a+m*((b-a)*inv(m,n)%n))%(m*n)
def pole(ell,r,ps,gs):
    C,c=0,ell*r
    for p,g in zip(ps,gs):
        C=crt(C,c,g*ell%p,p)
        c*=p
    return C,c

crt_count=pc=rc=origin=0
ps=(17,19,23,29)
for ell,r,d,g,k,A in product((1,2,3,4),(11,13),(3,5,7),range(1,4),range(1,4),(2,20,210,420)):
    u1,u2=d+g*ell,d+k*ell
    if g==k or max(u1,u2)>=r or gcd(d,ell)>1 or A%r==0:
        continue
    gs=(g,g,k,k)
    sg=(1,-1,-1,1)
    C,M=pole(ell,r,ps,gs)
    P4=prod(ps)
    assert gcd(d+C,M)==1
    xs=[]
    for gi in gs:
        ui=d+gi*ell
        xi=crt(-A*inv(ell,ui)%ui,ui,A*gi*inv(d,r)%r,r)
        xs.append(xi)
    for z in range(r):
        full=[(x+u*z)%(r*u)==0 for x,u in zip(xs,(u1,u1,u2,u2))]
        assert not(full[0] and full[2])
        if full[0] or full[2]:
            origin+=1
    for s in range(1,r):
        z=A*inv(ell,r)*(inv(s,r)-inv(d,r))%r
        for i in (0,2):
            ui=(u1,u2)[i//2]
            assert ((xs[i]+ui*z)*inv(ui,r))%r == A*inv(ell,r)*(inv(s,r)-inv(ui,r))%r
        rc+=1
    for aa in product((1,-2),repeat=4):
        Y=sum(e*a*(P4//p) for e,a,p in zip(sg,aa,ps))
        arch=F(0)
        old=F(0)
        for e,a,p,gi,xi in zip(sg,aa,ps,gs,xs):
            ui=d+gi*ell
            old+=F(e*a*xi*inv(p,r*ui),r*ui)
            arch-=F(e*A*a,ui*r*ell*p)
        new=F(A*Y*inv(d+C,M),M)+arch
        assert (old-new).denominator==1
        crt_count+=1
        for i,p in enumerate(ps):
            assert A*Y%p
            observed=set()
            for t in range(p):
                shifted=d+C+t*(M//p)
                assert (shifted-(d+C))%(M//p)==0
                if shifted%p:
                    observed.add(A*Y*inv(shifted,p)%p)
            assert observed==set(range(1,p))
            pc+=1

E=[]
for z,s,q in product((F(".28995"),F(".29005")),
                     (F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    h=z+s+q-1
    f=z+s-q
    p=z-f
    assert (z+p+s+2*f+4*s)==2*z+5*s+f  # Z_* and unused h
    E.append((h-s,(2*h-z-s)/2,2*h-z-s))
worst=tuple(max(v[i] for v in E) for i in range(3))
assert worst==(F("-.14745"),F("-.1423825"),F("-.284765"))
print(crt_count,pc,rc,origin,worst)
