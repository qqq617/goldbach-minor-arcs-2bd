#!/usr/bin/env python3
"""Exact finite checks for the pooled r-cross residue band, not the analytic moment."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

A=18480
D=(17,19,23,29)
G=range(1,5)
LS=range(1,8)
RS=(43,47,53)
PS=(59,61,67,71)
US=range(18,43)

def inv(a,q):
    if q == 1:
        return 0
    return pow(a,-1,q)

def modfrac(f,q):
    return f.numerator * inv(f.denominator,q) % q

rows=crt=shifts=origins=0
for h,dp,ell,r,j,k in product(range(-3,4),D,LS,RS,G,G):
    d=dp-h*ell
    u1,u2=dp+j*ell,dp+k*ell
    if h==0 or j==k or d not in D or j+h not in G or k+h not in G or u1 not in US or u2 not in US:
        continue
    D0=gcd(u1,u2)
    T1,T2=gcd(A,u1),gcd(A,u2)
    assert (k-j)%D0==0 and (k-j)%gcd(T1,T2)==0
    L=lcm(u1,u2)
    assert L==u1*u2//D0
    for v,u,T in ((j,u1,T1),(k,u2,T2)):
        c=r*u
        x=A*(v+h)*inv(d,c)%c
        y=A*v*inv(dp,c)%c
        assert x%u==y%u==(-A*inv(ell,u))%u
        assert (x-y)%c==u*(A*h*inv(d*dp,r)%r) and x!=y
        z0=0
        for z in range(r):
            X,Y=(x+u*z)%c,(y+u*z)%c
            assert X!=Y
            if X==0 or Y==0:
                z0+=1
                assert A%u==0
            for p,a in product(PS,(1,-2)):
                assert (a*(X-x)*inv(p,c))%c == u*(a*z*inv(p,r)%r)
                shifts+=1
            assert (X//T*ell +A//T)%(u//T)==0 # T divides X by unchanged x mod u
        assert z0<=2
        origins+=z0
    for a,b,aa,bb in product((1,-2),repeat=4):
        m1=F(a,PS[0])-F(b,PS[1])
        m2=F(aa,PS[2])-F(bb,PS[3])
        q1,q2,Q=r*u1,r*u2,r*L
        first=(Q//q1)*modfrac(-A*m1/ell,q1)+(Q//q2)*modfrac(A*m2/ell,q2)
        mid=modfrac(-F(A,ell)*(F(u2,D0)*m1-F(u1,D0)*m2),Q)
        shear=(Q//q2)*modfrac(-A*(m1-m2)/ell,q2)+modfrac(-A*((k-j)//D0)*m1,Q)
        assert first%Q==mid%Q==shear%Q
        crt+=1
    rows+=1

# Same true row gcd, and cardinality of its d' progression before primality gates.
modtests=0
for a,b,N,ell,j,k in product(range(1,11),range(1,11),(29,41),range(1,5),G,G):
    if j==k:
        continue
    d0=gcd(a,b)
    got=[d for d in range(1,N+1) if (d+j*ell)%a==0 and (d+k*ell)%b==0]
    if gcd(ell,a*b)==1 and d0 and (k-j)%d0:
        assert not got
    assert len(got)<=1+N*d0//(a*b)
    modtests+=1

colors=0
for ll in product(range(4),repeat=4):
    ids=sorted(set(ll))
    matches=0
    for cc in product(range(4),repeat=len(ids)):
        col=dict(zip(ids,cc))
        matches+= all(col[p] == k for k,p in enumerate(ll))
    assert matches==int(len(ids)==4)
    colors+=1

exponents=[]
for z,s,q in product((F(".28995"),F(".29005")),
                     (F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    f=z+s-q
    K=z+s+2*q-2
    exponents.append((K/2,2*K/3,-z,f/2+3*K/4,f+K,3*K/4))
worst=tuple(max(row[i] for row in exponents) for i in range(6))
assert worst==(F("-.1423825"),F("-0.284765")*F(2,3),F("-.28995"),
               F("-.19970625"),F("-.25703"),F("-.21357375"))
assert worst[1]+F(".187") == -F(853,300000)
print(rows,crt,shifts,origins,modtests,colors,worst)
