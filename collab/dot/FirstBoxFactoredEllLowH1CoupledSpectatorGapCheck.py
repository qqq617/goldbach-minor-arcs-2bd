#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

P=(13,17,19,23)
P1=(29,31,37,41)
ct=[0]*9

for p,p1,k,k1 in product(P,P1,range(-2,3),range(-2,3)):
    A=p*p1
    u=k*p1+k1*p
    assert (u*pow(p1,-1,p)-k)%p==0
    assert (u*pow(p,-1,p1)-k1)%p1==0
    assert (gcd(u,A)==1)==(k!=0 and k1!=0)
    for j,j1 in ((-4,-3),(-3,2),(2,-1),(4,5)):
        gap=j1-j
        lhs=F(j*u*pow(p1,-1,p),p)+F(j1*u*pow(p,-1,p1),p1)
        rhs=F(gap*u*pow(p,-1,p1),p1)+F(j*u,A)
        assert (lhs-rhs).denominator==1
        ct[0]+=1
    assert abs(u)<A//2
    ct[1]+=1

for c,p,p1 in product((-121,-109,-101,101,109,121),P,P1):
    C=abs(c)
    A=p*p1
    if gcd(c,A)>1: continue
    for x in range(-(C//2),C//2+1):
        if gcd(x,C)>1: continue
        hits=[]
        for v in range(-(C//4),C//4+1):
            if (p*v+x)%C: continue
            for delta in range(-4,5):
                if (p*v-c*delta)%p1: continue
                phase=-F(x*pow(A,-1,C),c)+F(delta*pow(p,-1,p1),p1)
                assert (phase-F(v,c*p1)).denominator==1
                t=(p*v+x)//c
                assert p==(c*t-x)//v  # v is nonzero because x is a c-unit
                assert (c*(t-delta)-x)%p1==0
                assert c*t-x!=0 and c*(t-delta)-x!=0
                hits.append((v,delta))
                ct[2]+=1
                if delta==0: ct[3]+=1
        assert len(hits)<=1
        ct[4]+=1
    for u,j,j1,x in product(range(-52,53),(-2,0,3),(-3,0,4),(-7,5)):
        gap=j1-j
        unit=int(gcd(u,A)==1)
        assert unit==1-int(u%p==0)-int(u%p1==0)+int(u%A==0)
        val=-F(u*x*pow(A,-1,C),c)+F(gap*u*pow(p,-1,p1),p1)+F(j*u,A)
        if u%p==0:
            w=u//p
            assert (val+F(w*x*pow(p1,-1,C),c)-F(j1*w,p1)).denominator==1
            ct[5]+=1
        if u%p1==0:
            w=u//p1
            assert (val+F(w*x*pow(p,-1,C),c)-F(j*w,p)).denominator==1
            ct[6]+=1
        if u%A==0:
            assert u==0 and val==0
            ct[7]+=1

corners=[]
for z,s,q in product(*[(F(a),F(b)) for a,b in (
     ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    B=F('.2899')
    D=F('.1060')
    base=max(q/4+s-3*z/4-3*B/4,3*q/4+s-F(1,2)-3*B/4)
    corners.append((base+(4*z+3*q-3+D)/4,
                    base+(z+q-1+D)/2))
    ct[8]+=1
assert tuple(map(max,zip(*corners)))==(F('-.0057275'),F('-.0148525'))
assert all(ct)
print("finite checks",ct)
print("simultaneous exponent corners",tuple(float(max(x)) for x in zip(*corners)))
