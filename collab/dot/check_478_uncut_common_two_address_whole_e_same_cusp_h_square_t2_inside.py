#!/usr/bin/env python3
"""Exact conditional centering by root orthogonality, t2-independent resultant, corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

r,s,t1,t2,t2p=13,17,19,23,29
C=r*s
cond=0
for jr in range(r):
    for h in range(-12,13):
        exps=[((jr+r*j)*h)%C for j in range(s)]
        if h==0:
            assert exps==[0]*s
        else:
            # One translate of all s-th roots; the nonzero h is not a
            # multiple of s. This is the exact conditional h mean.
            assert len(set(exps))==s and all((x-exps[0])%r==0 for x in exps)
        cond+=1

rows=0
for u,H,k,jmul in product((7,11,25),(6,8,11,16),(-2,-1,1,2),(-2,-1,1,2)):
    if gcd(u, r*s*t1*t2*t2p)!=1: continue
    j=jmul*t2
    Hp=H+u*k
    if gcd(H,r*t1*u)!=1 or gcd(Hp,s*t2*u)!=1: continue
    J0=(-j*Hp*pow(k,-1,t1))%t1
    pairs=[]
    for J in range(J0, J0+120*t1,t1):
        A=Hp*(J+u*j)
        if A<=0 or gcd(A,r*s*t1*t2*t2p)!=1: continue
        assert (H*J-A)%(u*t1)==0 and (Hp*J-A)%(u*t2)==0
        N1p=(Hp*J-A)//u
        assert N1p==-j*Hp and N1p!=0
        pairs.append((J,A))
        if len(pairs)>=2: break
    for J,A in pairs:
        for H2,k2 in product((7,9,10,12,15),(-3,-1,1,3)):
            H2p=H2+u*k2
            if gcd(H2,r*t1*u)!=1 or gcd(H2p,s*t2p*u)!=1: continue
            JP=A*pow(H2,-1,t1*u)%(t1*u)
            jp0=A*pow(H2p,-1,t2p*u)%(t2p*u)
            assert (JP-jp0)%u==0
            J2=JP+t1*u*(((jp0-JP)//u)*pow(t1,-1,t2p)%t2p)
            if J2==0: J2+=u*t1*t2p
            N2p=(H2p*J2-A)//u
            assert t2p and N2p and N2p%t2p==0
            Z=J-J2+u*j
            assert (Z*Hp*H2p-A*(H2p-Hp))%u==0
            M1=(Z*Hp*H2p-A*(H2p-Hp))//u
            assert J2*M1==(Z*Hp-A)*N2p+A*(N1p+j*Hp)
            assert M1==-Hp*N2p
            rows+=1

out=[]; zero=[]
for ss,gg in product((147645,147655),(27200,28250)):
    uu=F(1000000-gg-ss,2)
    out.append(8*(1492+F(2*ss-2*gg-uu,4)))
    zero.append(8*(1492+F(ss-gg-uu,4)))
assert max(out)==-331389 and max(zero)==-572299
assert all(x.denominator==1 and x<0 for x in out+zero)
assert rows>0
print(cond,"conditional mean modes;",rows,"actual independent t2 CRT/resultant-zero pairs;",
      "native maxima",max(out),max(zero),"/8000000.")
