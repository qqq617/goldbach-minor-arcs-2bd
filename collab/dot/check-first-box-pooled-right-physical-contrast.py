#!/usr/bin/env python3
"""Finite exact checks for the physical pooled lift selector."""
from fractions import Fraction as F
from itertools import product
from math import gcd

A=18480
D=(17,19,23,29)
G=range(1,5)
LS=range(1,8)
RS=(43,47,53)
PS=(59,61,67,71)
US=range(18,43)

def inv(a,q):
    return pow(a,-1,q)

tuples=locks=hits=matches=0
for h,dp,ell,r,j,k in product(range(-3,4),D,LS,RS,G,G):
    d=dp-h*ell
    u1,u2=dp+j*ell,dp+k*ell
    if h==0 or j==k or d not in D or j+h not in G or k+h not in G or u1 not in US or u2 not in US:
        continue
    tuples+=1
    caps=[]
    for i,(v,u) in enumerate(((j,u1),(k,u2))):
        c=u*r
        p,q=PS[2*i:2*i+2]
        x=A*(v+h)*inv(d,c)%c
        y=A*v*inv(dp,c)%c
        x0=-A*inv(ell,u)%u
        assert x%u==y%u==x0
        a=x*inv(p,c)%c
        b=y*inv(q,c)%c
        assert a and b  # Both genuine dual representatives are nonzero.
        T=(p*a-q*b)//u
        assert (p*a-q*b)%u==0
        caps.append((u,c,p,q,x,y,x0,a,b,T))
        for e,f in product(range(-2,3),repeat=2):
            aa,bb=a+c*e,b+c*f
            p_a,q_b=p*aa,q*bb
            assert p_a and q_b
            t=(p_a-q_b)//u
            assert (p_a-q_b)%u==0 and t%r==A*h*inv(d*dp,r)%r
            w=(p_a-x0)//u
            assert p_a==x0+u*w and q_b==x0+u*(w-t)
            assert w%r==((x-x0)//u)%r
            assert ell%r==((dp*dp*t-A*h)*inv(h*dp*t,r))%r
            hits+=1
    *_,T1=caps[0]
    u,c,p,q,x,y,x0,a,b,T2=caps[1]
    assert (T2-T1)%r==0
    for M in (-3,0,4):
        delta=(T1-T2)//r+M
        e=delta*inv(p,q)%q
        f=(p*e-delta)//q
        assert p*e-q*f==delta
        aa,bb=a+c*e,b+c*f
        assert p*aa%c==x and q*bb%c==y
        assert (p*aa-q*bb)//u==T1+r*M
        matches+=1

for Vs in product((4,9,13,22),repeat=4):
    a,b,c,d=Vs
    assert min(a,b)*min(c,d)*min(max(a,b),max(c,d)) == (a*b*c*d)//max(Vs)
    locks+=1
worst=max(z+2*s-1 for z,s in product((F(".28995"),F(".29005")),
                                     (F(".29989"),F(".300185"))))
assert worst==F("-.10958") and worst+F(".108")==F("-.00158")
print(tuples,hits,matches,locks,worst)
