#!/usr/bin/env python3
"""Finite opposite-cusp cosets and two-sided character phases only."""
from functools import lru_cache
from collections import Counter
from itertools import product
from math import gcd, lcm
from fractions import Fraction as F


def crt(xs, ms):
    Q=1
    for m in ms:
        Q*=m
    return sum(x*(Q//m)*pow(Q//m,-1,m) for x,m in zip(xs,ms) if m>1)%Q


cosets=shifts=phase=0
for U,L,v in product([2,3,5,7,11],[6,10,15,21,25,27,35,45,63],range(1,13)):
    c=U*v
    if gcd(c,L)>1:
        continue
    w=pow(L,-1,U)
    y=(L*w-1)//U
    assert L*w-U*y==1
    for A0 in range(c):
        if gcd(A0,c)>1:
            continue
        z=(A0*v-1)*pow(A0*L,-1,c)%c
        b=(A0*v-1-A0*L*z)//c
        a=A0-U*b
        d=v-L*z
        assert a*d-b*U*L*z==1
        D0=U*z*y+d*w
        assert D0==v*w-z and (A0*D0*L)%c==1
        assert (d-v)%L==0
        for z2 in [z-c,z+c]:
            b2=(A0*v-1-A0*L*z2)//c
            a2=A0-U*b2
            d2=v-L*z2
            D2=U*z2*y+d2*w
            assert a2*d2-b2*U*L*z2==1
            assert (D2-D0)%c==0
            shifts+=1
        cosets+=1
    for M in range(1,L+1):
        if L%M:
            continue
        for B in range(-9,10):
            assert (M*B*pow(L,-1,c)-B*pow(L//M,-1,c))%c==0
            phase+=1
print(cosets,"cosets;",shifts,"parabolic shifts;",phase,"nonunit input phases")


@lru_cache(None)
def units(m):
    if m==1:
        return {0:0}
    want=sum(gcd(x,m)==1 for x in range(m))
    for b in range(1,m):
        d={}
        j=1
        while j not in d:
            d[j]=len(d)
            j=j*b%m
        if len(d)==want:
            return d
    raise AssertionError("noncyclic local model")


cases=charcases=orth=0
for a,b,g in product([3],[5],[1,3,5,7,9,15,21,25]):
    ga=gb=1
    g0=g
    while g0%a==0:
        g0//=a
        ga*=a
    while g0%b==0:
        g0//=b
        gb*=b
    ms=[a*ga,b*gb,g0]
    M=a*b*g
    ds=[units(m) for m in ms]
    ns=list(map(len,ds))
    common=lcm(*ns)
    for s,t,p in product(range(1,20),range(1,20),[2,11,13,17]):
        if (s-t)%g or gcd(s*t*p,M)!=1:
            continue
        z=crt([s,t,s],ms)
        assert (z-s)%(a*g)==0 and (z-t)%(b*g)==0
        cases+=1
        for isel in ([0,0,0],[1,1,1],[2,3,4]):
            dst=sum(i*F(d[(p*z)%m],n) for i,d,m,n in zip(isel,ds,ms,ns))
            src=sum(i*(F(d[p%m],n)+F(d[x%m],n))
                    for i,d,m,n,x in zip(isel,ds,ms,ns,[s,t,s]))
            assert (dst-src).denominator==1
            charcases+=1
    for v in range(M):
        if gcd(v,M)>1:
            continue
        e=[d[v%m]*(common//n) for d,m,n in zip(ds,ms,ns)]
        counts=Counter(sum(i*x for i,x in zip(ii,e))%common
                       for ii in product(*map(range,ns)))
        m=gcd(common,*e)
        assert set(counts)==set(range(0,common,m)) and len(set(counts.values()))==1
        assert (len(counts)==1)==(v==1)
        orth+=1
print(cases,"compatible true z0 classes;",charcases,"two-sided phases;",orth,"exact CRT character orthogonality checks")
