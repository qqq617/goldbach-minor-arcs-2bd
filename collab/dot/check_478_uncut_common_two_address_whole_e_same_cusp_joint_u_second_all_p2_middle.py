#!/usr/bin/env python3
"""Exact lowest Laurent power, character exclusions and correction floors."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
N=0
for p in (5,7,11,13,17,19):
    m=p-1
    for a,j in product(range(m),repeat=2):
        f=(a+j)%m!=0
        f += int((-a+j)%m!=0)
        f0=int((a-j)%m!=0)+int((-a-j)%m!=0)
        assert f==f0
        d=2-f
        # Formal product L(X) times inverse L(X^-1). The actual leading
        # coefficient uses only L(0)=1; arbitrary later coefficients here.
        inv={0:F(1)}
        alphas=(F(2,3),F(3,2))[:d]
        for al in alphas:
            nxt=Counter()
            for e,w in inv.items():
                nxt[e]+=w; nxt[e-1]-=al*w
            inv=nxt
        W=Counter()
        for l in range(6):
            for e,w in inv.items():
                W[l+e]+=w*(l+1)
        expected=F(1)
        for x in alphas: expected*=-x
        assert min(W)==f-2 and W[f-2]==expected
        if f==0: assert W[-2]==1
        II=(2*j%m==0 and f==2)
        III=f<2
        assert not (II and III)
        assert (not II and not III)==(2*j%m!=0 and f==2)
        N+=1
    for a in range(m):
        assert sum(int((a+j)%m==0 or (-a+j)%m==0) for j in range(m))<=2
TH=F(7,64)
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
for f,i,s,g in product((0,1),(0,1),S,G):
    q=(3+i+f)*s
    qchar=f*s
    k=3*s; v=(2+i)*s+g
    assert qchar+max(k,v)<=q
    assert ((5+i)*s+g)/2-q<0
assert max((7*s-1)/2+TH-s for s in S)==F("-.0214875")
assert 1-F(1)-1==-1 and 1-F(3,2)-2==-F(5,2)
print("Laurent/compact character cases",N,"all natural correction",F("-.0214875"))
