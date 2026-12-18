#!/usr/bin/env python3
"""Actual signed physical-j rows, prime-color products and exact exponents."""
from fractions import Fraction as F
from itertools import product
from math import gcd

R=(5,7)
P=(23,29)
ACTIVE=(11,13)
OTHER=(31,37)
ct=[0]*9

for c,q in product((-111,-109,-103,-101,101,103,109,111),(4,6,8,9,10,15,16)):
    C=abs(c)
    rows={}
    actual=set()
    for r,p,s,j,z in product(R,P,ACTIVE,range(-2,3),range(-19,20)):
        if not z or gcd(r*p*s,c*q)>1: continue
        b=p*z
        x=b+c*j
        if not x or x%r or gcd(x,c)>1: continue
        a0=x//r
        assert p==(x-c*j)//z and gcd(a0,c)==1
        assert (x*pow(c,-1,p)-j)%p==0
        assert b%C==x%C
        assert b!=0
        actual.add((r,p,j,z,x))
        rows.setdefault((b%C,(r*p*s)%q),[]).append((r,p,s,j,z,b,x))
    for recs in rows.values():
        for (r,p,s,j,z,b,x),(rr,pp,ss,jj,zz,bb,y) in product(recs,repeat=2):
            db=b-bb
            dm=r*p*s-rr*pp*ss
            assert db%C==0 and dm%q==0
            if not dm:
                assert (r,p,s)==(rr,pp,ss)
                assert (z-zz)%C==0 and z==zz
                assert (j-jj)%r==0 and j==jj and x==y
                ct[0]+=1
            if db and dm:
                assert abs(db)>=C and abs(dm)>=q
                assert x%r==0 and y%rr==0
                ct[1]+=1
            if not db:
                ct[2]+=1
                if x!=y:
                    assert b==bb and c*(j-jj)==x-y
                    ct[3]+=1
    for r,p,j,z,x in actual:
        if not j:
            assert x%p==0
            ct[4]+=1
        for p1 in OTHER:
            if x%p1==0:
                assert p1!=p and x//r%p1==0
                if j==0: assert abs(x//r)>=p*p1
                else: ct[5]+=1
        ct[6]+=1
for p,s,k in product(P+OTHER,range(-5,6),range(-5,6)):
    if k==0: continue
    coeff=[0]*p
    for u in range(1,p): coeff[k*s*u%p]+=1
    assert coeff==([p-1]+[0]*(p-1) if s==0 else [0]+[1]*(p-1))
    ct[7]+=1

mx={}
for z,s,q in product(*[(F(a),F(b)) for a,b in (
     ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    B=F('.2899')
    j=F('.0530')
    bare=max(q/4+s-3*z/4-3*B/4,3*q/4+s-F(1,2)-3*B/4)
    spike=(4*z+3*q-3)/4
    harm=(z+q-1)/2
    S={'one train':bare+j/2+max(spike,harm),
       'mixed q spike I':q+3*s/4+z/2-F(3,4)-3*B/4+j/2,
       'mixed q spike II':3*q/4+3*s/4-F(1,2)-3*B/4+j/2}
    for k,v in S.items(): mx[k]=max(mx.get(k,F(-20)),v)
    ct[8]+=1
assert mx=={'one train':F('-.0057275'),'mixed q spike I':F('-.00826125'),
           'mixed q spike II':F('-.04391125')}
assert all(ct)
print("finite checks",ct)
print("exact corners",{k:float(v) for k,v in mx.items()})
