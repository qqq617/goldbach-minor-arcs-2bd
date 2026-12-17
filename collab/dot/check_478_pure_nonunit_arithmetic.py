#!/usr/bin/env python3
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random
from collections import defaultdict

RNG=Random(478)
def vp(n,p):
    if not n:return 80
    j=0
    while n%p==0:n//=p; j+=1
    return j

def canon(lst):
    tab=defaultdict(int)
    for sign,m,x,y,flag,k in lst:
        tab[m,x,y,flag,k]+=sign
    return [(sg,*a) for a,sg in tab.items() if sg]

def move(terms,r,c,t,sg=1):
    return [(sg*s,r*b,x*(c if t==0 else 1),y*(c if t==1 else 1),j,u)
            for s,b,x,y,j,u in terms]

def one(p,e,u,t):
    if e<0:return []
    if not u:return [(1,1,1,1,t,0)]
    if not e:return [(1,1,1,1,t,u)]
    if u==1:
        return canon(move(one(p,e-1,0,t),p,1,t)+
                     move(one(p,e-1,0,t),1,p,t)+
                     move(one(p,e-1,1,1-t),1,p,t,-1))
    m=min(e,u-1)
    vv=[]
    for a in range(m+1):
        vv+=move(one(p,e-m,u-m,t),p**a,p**(m-a),t)
    for a in range(m):
        vv+=move(one(p,e-m-1,u-m-1,t),p**(a+1),p**(m-a),t,-1)
    return canon(vv)

def both(p,e,u,v):
    a=min(u,v)
    if a>e:return []
    return move(one(p,e-a,u-a,0) if u>v else one(p,e-a,v-a,1),p**a,1,0)

def test_leaf(M,p,n,gate):
    a,b,c,d=M
    ans=0
    for sign,rt,c1,c2,t,u in gate:
        if a%c1 or b%c2 or c%(rt*c1) or d%(rt*c2):continue
        det=rt*c1*c2
        assert n%det==0
        aa,bb,cc,dd=a//c1,b//c2,c//(rt*c1),d//(rt*c2)
        assert aa*dd-bb*cc==n//det
        if u:
            assert gcd(n//det,p)==1
            if [cc,dd][t]%p**u:continue
        ans+=sign
    return ans

C=0
for _ in range(80000):
    p=RNG.choice((2,3,5,7,11))
    M=[RNG.randrange(-200,201)*p**RNG.randrange(0,4) for j in range(4)]
    a,b,c,d=M
    n=a*d-b*c
    if n<=0:continue
    e=vp(n,p)
    u,v=RNG.randrange(9),RNG.randrange(7)
    gates=both(p,e,u,v)
    assert len(gates)<=8*(e+1)**2
    assert test_leaf(M,p,n,gates)==int(c%p**u==d%p**v==0),(M,n,p,u,v)
    C+=1

V=0
for _ in range(50000):
    A=RNG.randrange(2,5000)
    b=RNG.randrange(1,9000)
    B=RNG.randrange(1,9000)
    D_b=gcd(A,b)
    d1=gcd(B,b)
    if A%d1:continue
    D=1
    for p in (2,3,5,7,11,13,17,19,23):
        if A%p==0 and RNG.randrange(2):D*=p
    if B%D:continue
    d3=1; Ds=gcd(D,b)
    B1=B//d1; b1=b//d1
    for p in (2,3,5,7,11,13,17,19,23):
        if Ds%p==0 and B1%p:d3*=p
    if d1%d3 or (A//d1)%(Ds//d3):continue
    cA=gcd(A//d1,b1*d3)
    assert d1*cA%d3==0
    Dst=d1*cA//d3; A2=A//(d1*cA)
    assert D_b%Dst==0
    v=b//Dst
    d=RNG.choice([x for x in range(1,min(v,200)+1) if v%x==0])
    qb=v//d
    E=RNG.choice([x for x in range(1,min(qb,300)+1) if qb%x==0])
    q1=qb//E
    for qtest in (q1,q1+1,max(1,2*q1-1),3*q1):
        bt=Dst*d*E*qtest
        bb=bt% d1==0
        vs=bb and gcd(A,bt)==D_b and gcd(Ds//d3,bt//d1)==1 and gcd(A2,d*E*qtest)==1
        # These direct matrix-sieve masks are affine prime-power conditions
        # on qtest once d,E's clipped A-valuations are fixed.
        ok=True
        for l in range(2,A+1):
            if A%l or any(l%k==0 for k in range(2,1+int(l**.5))):continue
            bval=vp(Dst,l)+vp(d,l)+vp(E,l)+vp(qtest,l)
            ok &= min(vp(A,l),bval)==vp(D_b,l) and bval>=vp(d1,l)
            if (Ds//d3)%l==0:ok &= bval==vp(d1,l)
            if A2%l==0:ok &= vp(d,l)+vp(E,l)+vp(qtest,l)==0
        assert bool(ok)==bool(vs)
        V+=1
    if all(x for x in (A2,d1,d3,cA)):
        Y,K,p,Po=[RNG.randrange(2,900) for _ in range(4)]
        ell2=Fraction(d*E*p*d1,d3*Y)
        rho2=Fraction(cA*d*E*K,d3*Po)
        assert Fraction(A2,B1*B1)*rho2/ell2==Fraction(A*K*Y,p*Po*B*B)
print(C,V)
assert C>35000 and V>30000
