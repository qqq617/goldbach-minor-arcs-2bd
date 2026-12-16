#!/usr/bin/env python3
"""Finite checks for the independent 31.16 45 and 444 row transfers."""
import cmath
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, pi


def ep(n, q):
    return cmath.exp(2j*pi*(n % q)/q)


def close(a, b):
    assert abs(a-b) < 1e-7, (a,b)


def check_prime_projection():
    count=0
    for u,r in ((11,23),(17,31),(29,47)):
        c=u*r
        for a,t,Q in product(range(-15,16),range(1,8),(13,19,91)):
            if gcd(Q,c)!=1 or gcd(t,u)!=1: continue
            got=0
            for z in range(1,r):
                x=(r*pow(r,-1,u)*t+u*pow(u,-1,r)*z)%c
                got+=ep(x*a*pow(Q,-1,c),c)/r
            sig=ep(t*a*pow(r*Q,-1,u),u)
            close(got,sig*(F(1)*(a%r==0)-F(1,r)))
            if a%r==0:
                close(sig,ep(t*(a//r)*pow(Q,-1,u),u))
            count+=1
    return count


def check_factor_masks_and_frequency():
    pairs=shift=forgot=0
    allp=(5,7,11,13,17)
    ss=[p*q for p,q in combinations(allp,2)]
    for s,t in product(ss,repeat=2):
        if s==t: continue
        d=gcd(s,t)
        for a,b in product(range(-19,20),repeat=2):
            if gcd(a,s)!=1 or gcd(b,t)!=1: continue
            n0=(a*t-b*s)//d
            Q0=s*t//d
            w=gcd(n0,Q0)
            assert n0 and w in (1,d)
            Q=Q0//w
            if w!=1:
                assert d not in (1,Q) and Q0==d*Q and Q%d!=0
                forgot+=1
            pairs+=1
    for q,p in product((11,13,17),(5,7)):
        for u in (19,23):
            c0=u*q
            if gcd(c0,p)!=1: continue
            for a,v in product(range(-60,61),(13,17,29)):
                if gcd(v*p,c0)!=1 or gcd(a,v)!=1: continue
                j,b=divmod(a,v)
                assert 0<b<v
                for x in (1,2,7,c0-1):
                    close(ep(a*x*pow(v*p,-1,c0),c0),
                          ep(j*x*pow(p,-1,c0),c0)*ep(b*x*pow(v*p,-1,c0),c0))
                    shift+=1
    return pairs,forgot,shift


def check_overlap_union():
    n=0
    primes=range(6)
    denom=list(combinations(primes,2))
    for zero in (0,1,3,6):
        z={p:complex((p[0]*3+p[1]+zero)%7,(p[1]*3+zero)%5)
           if sum(p)%7!=zero else 0j for p in denom}
        terms=[(frozenset(s+t),z[s]*z[t].conjugate())
               for s,t in product(denom,repeat=2) if len(set(s+t))==4]
        out=sum(a*b.conjugate() for (q1,a),(q2,b) in product(terms,repeat=2)
                if q1&q2)
        bysize=[]
        for k in range(1,5):
            acc=0.
            for A in combinations(primes,k):
                B=sum(v for I,v in terms if set(A)<=I)
                acc+=abs(B)**2
                n+=1
            bysize.append(acc)
        close(out,sum((-1)**i*v for i,v in enumerate(bysize)))
    return n


def check_corners():
    q45=[];q444=[]
    for y,p,e,d in product((275187,275389),(499481,499683),
                            (61595,61797),(165837,173500)):
        q=p+e
        L=d+e
        sig=p-d
        f=y-L
        h=y+sig+q-1000000
        q45.append((h,y,f,L,sig,3*h-2*y,2*h-sig,sig-2*L,
                    2*h-sig-f, y+F(3*sig,2)+3*q-2500000,
                    f+2*h-2*y+18000))
    for y,p,e,d,R in product((275187,275389),(499481,499683),
                              (61595,61797),(165837,168009),(165837,168009)):
        q=p+e
        sig=p-d
        f=y-d-e
        h=y+sig+q-1000000
        q444.append((h,f,3*h-2*y,2*h-sig,h-165837,
                    2*h-sig-3*R,3*h-2*y-2*R,
                    y+F(3*sig,2)+3*q-2500000))
    mx=lambda xs,i:max(z[i] for z in xs)
    mn=lambda xs,i:min(z[i] for z in xs)
    assert [mn(q45,i) for i in (0,2,3,4)]==[162244,39890,227432,325981]
    assert [mx(q45,i) for i in (0,2,3,4)]==[170715,47957,235297,333846]
    assert [mx(q45,i) for i in (5,6,7,8,9,10)]==[-38633,7584,-121018,-40171,-39402,-143593]
    assert [mx(q444,i) for i in (4,5,6,7)]==[4878,-489927,-370307,-39402]
    hmin=275187+F(2*499481,3)+561076-1000000
    assert hmin-168009==F(3724,3)
    assert mx(q444,7)+mx(q444,4)==-34524
    return len(q45),len(q444),str(hmin-168009),mx(q444,7)+mx(q444,4)


if __name__=="__main__":
    print("45 unit projections:",check_prime_projection())
    print("444 gcd/mask/shift identities:",check_factor_masks_and_frequency())
    print("shared-prime inclusion-exclusion:",check_overlap_union())
    print("exact corners (in millionths):",check_corners())

