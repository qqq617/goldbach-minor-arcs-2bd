#!/usr/bin/env python3
"""Signed h-a0/c Poisson zero-lift identities and exact power corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

R=(17,19)
Q1=(23,29)
Q2=(31,37)
Q3=(41,43)
checks=[0]*8

def divs(n):
    n=abs(n)
    ans=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0: ans.update((d,n//d))
    return sorted(ans)

for r,s0,s1,s2,k0,k1,k2 in product(R,Q1,Q2,Q3,(-3,-1,1,4),(-2,1,3),(-4,-1,2)):
    pp=(s0,s1,s2)
    kk=(k0,k1,k2)
    D=s0*s1*s2
    B=sum((D//s)*k for s,k in zip(pp,kk))
    assert B and gcd(B,D)==1 and abs(B)<D//2
    for s,k in zip(pp,kk):
        assert (B*pow(D//s,-1,s)-k)%s==0
        checks[0]+=1
    # In the illegal r|c_1 lift, zero address need not force r|eta.
    if B%r:
        c1=r
        eta=B
        assert eta*c1==r*B and eta%r
        checks[1]+=1
    for c1,h,a1 in product((1,-1,divs(B)[-1],-divs(B)[-1]),(1,2,-1),(-5,2)):
        if h<1: continue
        c=h*c1
        a0=h*a1
        if gcd(c,r*D)>1: continue
        assert h in divs(gcd(c,a0))
        assert gcd(c1,r*D)==1 and gcd(h,r*D)==1
        original=sum(F(k*r*a0*pow(c,-1,s),s) for s,k in zip(pp,kk))
        transformed=F(r*a1*B*pow(c1,-1,D),D)
        assert (original-transformed).denominator==1
        checks[2]+=1
        eta=r*(B//c1)
        j0=(eta*c1-r*B)//D
        assert j0==0 and eta%r==0 and gcd(eta,D)==1
        eta1=eta//r
        assert eta1*c1==B
        recovered=tuple((eta1*c1*pow(D//s,-1,s))%s for s in pp)
        assert recovered==tuple(k%s for s,k in zip(pp,kk))
        checks[3]+=1
        if abs(c1)==1: checks[4]+=1
        for shift in (-3,-1,1,4):
            v=eta+shift*D
            delta=v*c1-r*B
            assert delta%D==0 and delta//D==shift*c1!=0
            checks[5]+=1

for s0,s1,s2,t0,t1,t2 in product(Q1,Q2,Q3,Q1,Q2,Q3):
    if s0*s1*s2==t0*t1*t2:
        assert (s0,s1,s2)==(t0,t1,t2)
        checks[6]+=1

out=[]
for n,s,q,b,F0 in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('.2899','.2903'),('.2160','.2700'))]):
    k=n+q+s-1
    base=q/4+5*s/4-3*n/4-k/2-3*b/4
    gain=F0/4+b/2+k-5*s/4
    off=base+gain
    assert off==3*q/4-n/4+s/2-F(1,2)-b/4+F0/4
    diag=(q-s-n-b)/4   # using F0 <= W
    out.append((off,diag))
    checks[7]+=1
mx=tuple(map(max,zip(*out)))
assert mx==(F('-.005495'),F('-.07931'))
assert all(checks)
print("zero a0-Poisson signed, unit, joint-diagonal checks",checks)
print("exact relative linear corners",tuple(map(float,mx)))
