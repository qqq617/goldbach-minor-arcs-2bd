#!/usr/bin/env python3
"""Finite arithmetic and exact parameter audits for the dual middle-content proof."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

def cc(a,q):
    r=a%q
    return r-q if 2*r>q else r

ps=(11,13,17,19)
m=prod(ps)
count=[0]*6
for w in (6,8,9,10,12,14,15,16,21,25,27,35):
    if gcd(w,m)>1:
        continue
    for h in ps:
        t=m//h
        for x in range(w):
            if gcd(x,w)>1: continue
            y=pow(x,-1,w)
            for D in range(-3*w,3*w+1):
                if gcd(D,m)>1: continue
                z=cc(D*x*pow(t,-1,w),w)
                b=z*y*t-D
                assert b%w==0 and b!=0
                assert pow(y,-1,w)==x
                assert (z==0)==(D%w==0)
                count[0]+=1
                count[1]+=(z==0)
                count[2]+=(gcd(D,w)>1 and z!=0)
for r,rp in combinations(ps,2):
    m2=r*rp
    for u,v in product(range(-3,4),repeat=2):
        if not u or not v: continue
        D=u*rp-v*r
        assert gcd(D,m2)==1 and D
        if 2*abs(D)>=m2: continue
        for c,n in product(range(-20,21),range(-12,13)):
            if not c or 2*abs(c*n)>=m2: continue
            if (n*c-D)%m2==0:
                assert n!=0 and n*c==D
                count[3]+=1
for r in ps:
    for c,a in product(range(-36,37),range(-24,25)):
        if not c or not a or gcd(a,c)>1 or c%r==0: continue
        x=r*a
        assert gcd(x,c)==1
        for p in ps:
            if c%p==0: continue
            for i,j in product(range(2,9),repeat=2):
                k=i*j
                assert c*x!=0 and ((k*x)*pow(k*c,-1,p)-x*pow(c,-1,p))%p==0
                if abs(c)>1: assert (k*x)%(k*c)!=0
                count[4]+=1
for w,r,t,a in product(range(2,13),ps,range(-13,14),range(-17,18)):
    c=w*t
    if not c or not a or gcd(a,c)>1 or c%r==0: continue
    assert gcd(r*a,w*t)==1 and (r*a)%(w*t)!=0
    count[5]+=1

mx={}
for z,s,q,b,g,B in product(*[(F(a),F(b)) for a,b in (
  ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
  ('0','.0054'),('0','.00275'),('.3810','.4752'))]):
    W=z-g
    H=z+s+q-1
    D=b+2*s+H
    X=b+3*s-B
    vals={
      'single-prime h ratio':2*b+F(5,2)*s-2*B,
      'mean active diagonal':F(3,2)*(b+s)-W-B/2,
      'mean active offdiagonal':b+s-W-F('.0370')/2,
      'largest X_*':X,
      'negative minimum CS/X_*':X-W-s,
      'delta/W threshold':D-W,
      'maximum V-W':B-s-W,
      'negative minimum V':s-B,
      'two-prime h gap':B-2*s,
    }
    for label,t in vals.items(): mx[label]=max(mx.get(label,F(-9)),t)
want={
 'single-prime h ratio':'-.0007375','mean active diagonal':'-.0193225',
 'mean active offdiagonal':'-.000115','largest X_*':'.524955',
 'negative minimum CS/X_*':'-.062430','delta/W threshold':'.471205',
 'maximum V-W':'-.111890','negative minimum V':'-.080815',
 'two-prime h gap':'-.124580',
}
for k,v in want.items(): assert mx[k]==F(v),(k,mx[k],F(v))
print('finite checks',count)
print('exact corner maxima',{k:float(v) for k,v in mx.items()})
