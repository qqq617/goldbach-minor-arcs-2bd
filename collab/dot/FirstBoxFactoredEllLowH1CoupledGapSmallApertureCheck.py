#!/usr/bin/env python3
"""Exact finite checks of common translated t centers, signed unit IE, and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, floor

P=(127,131,137)
P1=(139,149,151)
CAP=(-7,-3,0,2,6)
GAP=range(-7,8)
count=[0]*8

for c,p,p1,L,Xt,x0 in product((-101,-99,-7,-1,1,7,99,101),P,P1,
                              (7,11),(F(-10001,3),F(-9997,5),F(10001,3),F(9997,5)),
                              range(9)):
    C=abs(c)
    if gcd(C,p*p1)>1 or not 0<=x0<C or gcd(x0,C)>1:
        continue
    P2=p*p1
    def inv(x,m): return pow(x,-1,m) if m!=1 else 0
    assert max(abs(l) for l in CAP)<=L
    mid=-Xt/p
    v_list=[v for v in range(floor(mid-F(C,3))-1,floor(mid+F(C,3))+2)
            if abs(v-mid)<=F(C,3) and (p*v+x0)%C==0]
    assert len(v_list)<=1
    for v in v_list:
        d_list=[d for d in GAP if (p*v-c*d)%p1==0]
        assert len(d_list)<=1
        for d in d_list:
            freq=-F(x0*inv(P2,C),c)+F(d*inv(p,p1),p1)
            assert (freq-F(v,c*p1)).denominator==1
            j=(p*v+x0)//c
            assert p*v==c*j-x0
            assert (c*(j-d)-x0)%p1==0
            for l in CAP:
                E=v+(c*l+Xt)/p
                # Both carrier positions on the identical original translated real line.
                assert j-(x0-Xt)/c+l==p*E/c
                assert j-d-(x0-Xt)/c+(l+d)==p*E/c
                if C>1:
                    assert c*j-x0 and c*(j-d)-x0
                elif c*j-x0==0 or c*(j-d)-x0==0:
                    assert v==0 and d==0 and abs(E)>1
                count[0]+=1
    for pp,other in ((p,p1),(p1,p)):
        mid=-Xt/pp
        vv=[v for v in range(floor(mid-F(C,3))-1,floor(mid+F(C,3))+2)
            if abs(v-mid)<=F(C,3) and (pp*v+x0)%C==0]
        assert len(vv)<=1
        for v in vv:
            assert (-F(x0*inv(pp,C),c)-F(v,c)).denominator==1
            j=(pp*v+x0)//c
            for lift in CAP:
                E=v+(c*lift+Xt)/pp
                assert j-(x0-Xt)/c+lift==pp*E/c
                if C>1: assert c*j-x0
                count[1]+=1
        if C==1:
            for lift in CAP:
                assert abs((c*lift+Xt)/pp)>1   # v=0 is in a genuine far Schwartz tail
                count[2]+=1
    for v0,v1,l,d in product((-2,0,3),(-1,0,2),CAP,(-4,0,6)):
        u=v0*p1+v1*p
        assert (gcd(u,P2)==1)==bool(v0 and v1)
        assert int(gcd(u,P2)==1)==1-int(u%p==0)-int(u%p1==0)+int(u%P2==0)
        phase=-F(u*x0*inv(P2,C),c)+F(d*u*inv(p,p1),p1)+u*(F(l,P2)+Xt/(c*P2))
        raw=-F(u*x0*inv(P2,C),c)+F(l*u*inv(p1,p),p)+F((l+d)*u*inv(p,p1),p1)+u*Xt/(c*P2)
        assert (phase-raw).denominator==1
        assert u*Xt/(c*P2)==v0*Xt/(c*p)+v1*Xt/(c*p1)
        count[3]+=1
        if u%p==0:
            w=u//p
            one=-F(w*x0*inv(p1,C),c)+w*(F(l+d,p1)+Xt/(c*p1))
            assert (phase-one).denominator==1
            count[4]+=1
        if u%p1==0:
            w=u//p1
            one=-F(w*x0*inv(p,C),c)+w*(F(l,p)+Xt/(c*p))
            assert (phase-one).denominator==1
            count[5]+=1
        if u%P2==0:
            assert u==0 and phase==0
            count[6]+=1

out=[]
for n,s,q in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    B,C,D=map(F,('.2899','.0200','.1260'))
    assert s/2>C
    off=q/4+s-3*n/4-3*B/4
    diag=3*q/4+s-F(1,2)-3*B/4
    g0=(4*n+3*q-3+D)/4
    g1=(n+q-1+D)/2
    out.append((off-C/4+g0,off-C/4+g1,diag-C/2+g0,diag-C/2+g1))
    count[7]+=1
mx=tuple(map(max,zip(*out)))
assert mx==tuple(map(F,('-.0057275','-.0098525','-.01194','-.01609')))
assert all(v<F('-.0054') for v in mx) and all(count)
print("finite translated-pair, unit-IE and corner checks",count)
print("exact relative powers",tuple(map(float,mx)))
