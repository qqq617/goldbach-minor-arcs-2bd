#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random
from math import gcd,isqrt
rng=Random(23511)
def data(E,P,A,B):
    W=[E[(i-1)%3]*A[i]-E[i]*B[(i-1)%3] for i in range(3)]
    v=sum((F(1,E[i])*(F(A[i],P[i])-F(B[i],P[(i+1)%3])) for i in range(3)),F(0))
    assert v==sum((F(W[i],E[i]*E[(i-1)%3]*P[i]) for i in range(3)),F(0))
    for i in range(3):
        assert (v.denominator%P[i]!=0)==(W[i]%P[i]==0)
    return W,v
def modf(a,m): return a.numerator*pow(a.denominator,-1,m)%m

# A non-vacuous rational pole zero in the genuine all-six-surviving phase.
U,R=59,127
E=[2,3,5]; G=[3,4,6]; D=[U-E[i]*G[i] for i in range(3)]
P=[101,107,113]; A=[19,-13,16]; B=[27,-13,-3]
W,v=data(E,P,A,B); assert all(W) and v==0
X=sum((F(G[i],D[i])*(F(A[i],P[i])-F(B[i],P[(i+1)%3])) for i in range(3)),F(0))
assert all(X.denominator%p==0 for p in D+P)
for i in range(3):
    z=(F(G[i],U*D[i])-(F(1,D[i])-F(1,U))/E[i])
    assert z==0
    s=W[i]//P[i]
    h=gcd(s,E[(i-1)%3])
    m=E[(i-1)%3]//h
    assert (s*P[i]+E[i]*B[(i-1)%3])%E[(i-1)%3]==0
    if m>1:
        assert (P[i]+(E[i]*B[(i-1)%3]//h)*pow(s//h,-1,m))%m==0

# The gate exclusivity calculation is exact for independent signed digits.
nn=0
for _ in range(5000):
    i,j=rng.sample(range(3),2)
    p=rng.choice(P); a,b=rng.choice([*range(-26,0),*range(1,27)]),rng.choice([*range(-26,0),*range(1,27)])
    Wl=E[j]*a-E[i]*b; Wd=G[i]*D[j]*a-G[j]*D[i]*b
    assert Wd==U*(G[i]*a-G[j]*b)-G[i]*G[j]*Wl
    if G[i]*abs(a)+G[j]*abs(b)<p:
        assert not(Wl%p==0 and Wd%p==0)
    nn+=1

# Exact modular recovery after all right primes have canceled in nu.
mm=0
for _ in range(1800):
    E=rng.sample([2,3,4,5,6,7,8],3)
    P=[101,103,107]
    A=[rng.choice([*range(-17,0),*range(1,18)]) for i in range(3)]
    B=[0]*3
    for i in range(3):
        p=P[i]; B[(i-1)%3]=(E[(i-1)%3]*A[i]*pow(E[i],-1,p)+p//2)%p-p//2
    if not all(B): continue
    W,v=data(E,P,A,B)
    assert all(W[i]%P[i]==0 for i in range(3))
    S=[W[i]//P[i] for i in range(3)]
    L=E[0]*E[1]*E[2]
    assert v==F(sum(E[(i+1)%3]*S[i] for i in range(3)),L)
    for m in [109,113]:
        w=modf(v,m)
        for i in range(3):
            ss=(L*w-sum(E[(j+1)%3]*S[j] for j in range(3) if j!=i))*pow(E[(i+1)%3],-1,m)
            assert (ss-S[i])%m==0
            if 2*abs(S[i])<m: assert (ss+m//2)%m-m//2==S[i]
            mm+=1

# Check the exact extracting-common-gcd factorization used in the triangle count.
tri=0
for x,y,z in product(range(2,16),repeat=3):
    t=gcd(gcd(x,y),z)
    e=[x//t,y//t,z//t]
    dd=[gcd(e[0],e[1]),gcd(e[1],e[2]),gcd(e[2],e[0])]
    assert all(gcd(dd[i],dd[(i+1)%3])==1 for i in range(3))
    assert all(e[i]%(dd[i]*dd[(i-1)%3])==0 for i in range(3))
    assert gcd(x,y)*gcd(y,z)*gcd(z,x)==t**3*dd[0]*dd[1]*dd[2]
    tri+=1

corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
assert max(5*h(n,s,q)-q-s for n,s,q in corners)==F('-.099010')
assert max(4*h(n,s,q)+s-2*q for n,s,q in corners)==F('-.213875')
assert max(3*h(n,s,q)-2*(q-s) for n,s,q in corners)==F('-.066425')
print(nn,'gate tests;',mm,'modular recovery tests;',tri,'gcd triangle factorizations; nonvacuous pure witness and corners pass.')
