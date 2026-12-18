#!/usr/bin/env python3
"""Finite checks and exact endpoint audit for the single nonspike prime."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

def centered(a,w):
    a%=w
    return a-w if 2*a>w else a

ps=(11,13,17,19)
r=ps[0]
ms=prod(ps)
count=[0]*4
for h in ps[1:]:
    t=ms//h
    for w in range(3,36):
        if gcd(w,ms)>1: continue
        for x in range(w):
            if gcd(x,w)!=1: continue
            for D in range(-17,18):
                if gcd(D,ms)>1: continue
                z=centered(D*x*pow(t,-1,w),w)
                assert z%w==(h*D*x*pow(ms,-1,w))%w
                assert (z==0)==(D%w==0)
                count[0]+=1
for a,D in product(range(-45,46),range(-45,46)):
    if not a or not D or gcd(a,D)>1 or D%r==0: continue
    x=r*a
    if x%D==0: assert abs(D)==1 and abs(x//D)>=r
    for l in range(-10,11):
        assert x!=l*D
        count[1]+=1
for p,q in combinations(ps,2):
    m=p*q
    for u,v in product(range(-3,4),repeat=2):
        if not u or not v: continue
        D=u*q-v*p
        assert gcd(D,m)==1
        if 2*abs(D)>=m: continue
        for c,n in product(range(-21,22),range(-9,10)):
            if not c or 2*abs(n*c)>=m: continue
            if (n*c-D)%m==0:
                assert n!=0 and n*c==D
                count[2]+=1
for a,w in product(range(-50,51),range(3,42)):
    if not a%w: continue
    f=gcd(a,w)
    hist=[0]*w
    for x in range(w):
        if gcd(x,w)==1: hist[(a*x)%w]+=1
    assert not hist[0] and max(hist)<=f
    assert all(not h or z%f==0 for z,h in enumerate(hist))
    count[3]+=1

worst={}
for z,s,q,b,g,D in product(*[(F(a),F(b)) for a,b in (
  ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
  ('0','.0054'),('0','.00275'),('.3392','.3670'))]):
    W=z-g
    Fp=z+s-q
    vals={
      'linear volume':-Fp/2+F(9,8)*s-D,
      'linear floor':-Fp/2+F(7,8)*s-F(3,4)*D,
      'negative minimum V':s-D,
      'maximum V/W':D-s-W,
      'negative minimum X*/S':D-b-2*s,
    }
    for k,v in vals.items(): worst[k]=max(worst.get(k,F(-9)),v)
expect={
 'linear volume':'-.015309375','linear floor':'-.005555625',
 'negative minimum V':'-.039015','maximum V/W':'-.220090',
 'negative minimum X*/S':'-.232780'
}
for k,v in expect.items(): assert worst[k]==F(v),(k,worst[k])
print("finite checks",count)
print("corner power maxima",{k:float(v) for k,v in worst.items()})
