#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random

def data(ds,gs,ps,aa,bb):
    W=[gs[i]*aa[i]*ds[(i-1)%3]-gs[(i-1)%3]*bb[(i-1)%3]*ds[i] for i in range(3)]
    x=sum((F(gs[i],ds[i])*(F(aa[i],ps[i])-F(bb[i],ps[(i+1)%3])) for i in range(3)),F(0))
    assert x==sum((F(W[i],ps[i]*ds[i]*ds[(i-1)%3]) for i in range(3)),F(0))
    assert all(W)
    for i in range(3):
        assert (x.denominator%ps[i]!=0)==(W[i]%ps[i]==0)
        assert (x.denominator%ds[i]!=0)==((aa[i]*ps[(i+1)%3]-bb[i]*ps[i])%ds[i]==0)
    return W,x

# A genuine rational-zero configuration with all d_i, p_i, and l_i distinct.
ds=[41,53,59]; ps=[101,107,113]; gs=[1,1,1]; u=61
assert len({(u-ds[i])//gs[i] for i in range(3)})==3
aa=[-10,-9,-9]; bb=[-11,-10,-7]
W,x=data(ds,gs,ps,aa,bb)
assert x==0
for i in range(3):
    t=W[i]//ps[i]
    assert 0<abs(t)<min(ds)/2
    aeq=gs[i]*ds[(i-1)%3]*bb[i]*pow(ps[(i+1)%3],-1,ds[i])
    peq=-gs[(i-1)%3]*bb[(i-1)%3]*ds[i]*pow(t,-1,ds[(i-1)%3])
    assert (t-aeq)%ds[i]==0 and (ps[i]-peq)%ds[(i-1)%3]==0
    assert (ps[i]*t+gs[(i-1)%3]*bb[(i-1)%3]*ds[i])//(gs[i]*ds[(i-1)%3])==aa[i]

rng=Random(4123)
checked=0
for _ in range(2000):
    aa=[rng.choice([*range(-19,0),*range(1,20)]) for _ in range(3)]
    bb=[0]*3
    for i in range(3):
        p=ps[i]
        bb[(i-1)%3]=(gs[i]*aa[i]*ds[(i-1)%3]*pow(gs[(i-1)%3]*ds[i],-1,p)+p//2)%p-p//2
    if not all(0<abs(b)<min(ds) for b in bb): continue
    W,x=data(ds,gs,ps,aa,bb)
    assert all(W[i]%ps[i]==0 for i in range(3))
    ts=[W[i]//ps[i] for i in range(3)]
    B=sum(ts[i]*ds[(i+1)%3] for i in range(3))
    D=ds[0]*ds[1]*ds[2]
    assert x==F(B,D)
    for i in range(3):
        t=ts[i]; o=(i+1)%3
        # A=2 is a unit here. Solve the modular u frequency for t_i.
        v=2*B*pow(D,-1,u)%u
        z=(v*D*pow(2,-1,u)-sum(ts[j]*ds[(j+1)%3] for j in range(3) if j!=i))*pow(ds[o],-1,u)
        assert (z-t)%u==0
        if 2*abs(t)<u: assert (z+u//2)%u-u//2==t
        m=ds[(i-1)%3]
        if t%m:
            peq=-gs[(i-1)%3]*bb[(i-1)%3]*ds[i]*pow(t,-1,m)
            assert (ps[i]-peq)%m==0
        checked+=1

corners=list(product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))))
h=lambda n,s,q:n+s+q-1
f=lambda n,s,q:n+s-q
assert max(5*h(n,s,q)-2*s-n for n,s,q in corners)==F('-.126745')
assert max(6*h(n,s,q)-4*s for n,s,q in corners)==F('-.284330')
assert max(f(n,s,q)+h(n,s,q)-s for n,s,q in corners)==F('-.119715')
assert F('.1266')-F('.126745')==F('-.000145')
print(checked,'arbitrary digit/recovered right CRT checks; exact real-zero witness and 8 corners pass.')
