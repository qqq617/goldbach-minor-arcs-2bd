#!/usr/bin/env python3
"""P-side unit old gauge, original inverse-Hecke columns and frozen corners."""
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd


def mul(X,Y):
    a,b,c,d=X
    e,f,g,h=Y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def adj(X):
    a,b,c,d=X
    return d,-b,-c,a


def W(Q,D,a,c):
    z=pow(D*a,-1,(Q//D)*c)
    b=(D*a*z-1)//((Q//D)*c)
    return D*a,b,Q*c,D*z


level_cases=0
for p,s,r,t1 in permutations([5,7,11,13,17],4):
    D=r*t1
    q0=D*s
    L=p*q0
    V=W(q0,D,1,1)
    for a,c in product((1,-1,2,-2),(1,2,3,4)):
        if gcd(D*a,(L//D)*c)>1:
            continue
        Z=W(L,D,a,c)
        z0,z1,z2,z3=Z
        for U in (Z,(z0,p*z1,z2//p,z3)):
            U0=mul(U,adj(V))
            assert all(x%D==0 for x in U0)
            assert U0[2]%(q0*D)==0
            assert U0[0]*U0[3]-U0[1]*U0[2]==D*D
            level_cases+=1


def local_seq(x,n):
    v=[1,x]
    while len(v)<=n:
        v.append(x*v[-1]-v[-2])
    return v


hecke_cases=0
for lamb,sign_m,sign_p in product((F(0),F(2,3),F(-3,4),F(5,2)),
                                   (F(3,7),F(-2,9)),(F(0),F(7,5))):
    L=local_seq(lamb,12)
    for m,n in product(range(7),repeat=2):
        for normal in (sign_m,sign_p):
            # At prime powers the inverse Hecke sum has only a=1 or a=p.
            expected=normal*L[m]*L[n]
            if min(m,n)>0:
                expected-=normal*L[m-1]*L[n-1]
            assert expected==normal*L[m+n]
            hecke_cases+=1

corners=[]
for s,g,c,d in product([147645,147655],[27200,28250],[0,2000],[0,3100]):
    assert g<s
    J=F(1000000-c+g-s,2)
    rel=s-d-J-s+F(109375)+2*s
    assert rel==F(5*s,2)-500000-F(g,2)+109375+F(c,2)-d
    native=128*(F(rel,2)+1492)
    assert native.denominator==1 and native<0
    corners.append((rel,native))
assert max(x for x,_ in corners)==F(-68175,2)
assert max(x for _,x in corners)==-1990624
print(level_cases,"exact representative gauges;",hecke_cases,"signed local Hecke checks;")
print(len(corners),"corners, native max",max(x for _,x in corners),"over 128000000")
