#!/usr/bin/env python3
"""Finite algebra and power checks for FirstBoxPooledRightMixedCRTBand.md."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

def inv(a,q):
    return pow(a,-1,q) if q>1 else 0

def ef(f,q):
    return f.numerator*inv(f.denominator,q)%q

crt_cases=local_crt=noncoprime=0
for D,U,V in product(range(1,8),range(2,8),range(2,8)):
    r=11
    if gcd(U,V)!=1:
        continue
    if gcd(D,U*V)>1:
        noncoprime+=1
    u,v,Q=D*U,D*V,r*D*U*V
    assert gcd(u,v)==D and lcm(u,v)==D*U*V
    for t,y,ta in product((0,1,r*D-1),range(U*V),(0,1,2,Q-1)):
        z=t+r*D*y
        y1,y2=y%U,y%V
        new=(ta*t+r*D*(ta*inv(V,U)*y1*V+ta*inv(U,V)*y2*U))%Q
        assert new==ta*z%Q
        assert z%(r*u)==t+r*D*y1 and z%(r*v)==t+r*D*y2
        m1,m2=F(2,13)-F(3,17),F(-3,19)-F(1,23)
        raw=(V*ef(z*m1,r*u)-U*ef(z*m2,r*v))%Q
        assert raw==ef(z*(V*m1-U*m2),Q)
        crt_cases+=1
    for X,Y,t in product((0,1,3,7),repeat=3):
        if X%r==Y%r:
            continue
        seen=[(int((X+t+r*D*y)%(r*u)==0),int((Y+t+r*D*y)%(r*u)==0)) for y in range(U)]
        assert sum(x+y for x,y in seen)<=1
        local_crt+=1
assert noncoprime

reduced=0
for D,U in product(range(1,8),range(2,8)):
    r=11
    c=r*D*U
    for k,X,t,y in product((-3,-1,0,1,2),range(6),range(7),range(U)):
        n=U*k
        assert (n*(X+t+r*D*y)*inv(13*17,c))%c == U*((k*(X+t)*inv(13*17,r*D))%(r*D))
        reduced+=1

records=0
for U,S,H in ((5,19,3),(9,23,4),(12,29,5),(25,43,9)):
    qs=[q for q in range(S,2*S) if gcd(q,U)==1]
    for p,a in product(qs,range(1,H+1)):
        d=gcd(a,U)
        for b in range(-H,H+1):
            if not b:
                continue
            ll=[q for q in qs if (a*q-b*p)%U==0]
            if b%d:
                assert not ll
            else:
                assert all(q%(U//d)==(b//d)*p*inv(a//d,U//d)%(U//d) for q in ll)
                assert len(ll)<=1+S*d//U
            records+=1

exps=[]
for z,s,q in product((F(".28995"),F(".29005")),
                     (F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    f=z+s-q
    h=z+s+q-1
    p=z-f
    assert 2*h+2*f+s/2-z-p==3*z+F(11,2)*s-q-2
    assert h+f-z==z+2*s-1
    exps.append((h-s,3*z+F(11,2)*s-q-2,h-p))
worst=tuple(max(row[i] for row in exps) for i in range(3))
assert worst==(F("-.14745"),F("-.0412325"),F("-.10958"))
assert worst[1]+F(".040")==F("-.0012325")
print(crt_cases,local_crt,noncoprime,reduced,records,worst)

fixed_d=0
for D in range(1,24):
    for N,Fbox in ((113,27),(173,37)):
        us=sum(u%D==0 for u in range(N,2*N+1))
        jk=sum(j!=k and (j-k)%D==0 for j,k in product(range(1,Fbox+1),repeat=2))
        assert us<=1+N//D and jk<=2*Fbox*(Fbox//D)
        fixed_d+=1
strong=[]
for z,s,q in product((F(".28995"),F(".29005")),
                     (F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    f=z+s-q
    h=z+s+q-1
    p=z-f
    base=2*h+s/2-z-p
    assert base==z+F(7,2)*s+q-2
    assert base+f==2*z+F(9,2)*s-2
    strong.append((base+f,base))
strongest=tuple(max(row[i] for row in strong) for i in range(2))
assert strongest==(F("-.0690675"),F("-.0968025"))
assert strongest[0]+F(".068")==F("-.0010675")
assert strongest[1]+F(".005")+F(".090")==F("-.0018025")
print(fixed_d,strongest)
