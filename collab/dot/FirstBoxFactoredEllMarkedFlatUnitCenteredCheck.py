#!/usr/bin/env python3
"""Finite checks for exact unit centering and asymmetric normalizations."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

count=[0]*6
for w in range(3,48):
    U=[x for x in range(w) if gcd(x,w)==1]
    phi=len(U)
    P={x:F(1+(3*x*x+7*x)%29,17) for x in U}
    avg=sum(P.values())/w
    flat=w*avg/phi
    pc={x:P[x]-flat for x in U}
    assert sum(pc.values())==0
    for a in range(-2*w,2*w+1):
        if not a: continue
        for t in U:
            a0=(a*pow(t,-1,w))%w
            # Coefficients of the exact finite d-average under exponent
            # 0; all other geometric averages are zero.
            density=sum(pc[x] for x in U if (a0*x)%w==0)/w
            assert density==0
            count[0]+=1
            if a%w==0:
                assert all((a0*x)%w==0 for x in U)
                count[1]+=1
            else:
                f=gcd(a,w)
                hist=[sum((a0*x-z)%w==0 for x in U) for z in range(w)]
                assert hist[0]==0 and max(hist)<=f
                assert all(not v or z%f==0 for z,v in enumerate(hist))
                count[2]+=1

ps=(11,13,17,19)
for c in range(90,190):
    for p,pp in product(ps,repeat=2):
        if gcd(c,p*pp)>1: continue
        for u,v in product(range(-3,4),repeat=2):
            if not u or not v: continue
            d=u*pp-v*p
            # Finite full x orthogonality, represented by its integer
            # frequency indicator; admissible scale has no wrap.
            if abs(d)>=c: continue
            coeff=(u*pow(p,-1,c)-v*pow(pp,-1,c))%c
            assert (coeff==0)==(d==0)==(p==pp and u==v)
            count[3]+=1
for w,q in product(range(2,23),range(2,19)):
    layers={}
    for x in range(q*w):
        if gcd(x,w)!=1: continue
        d=gcd(x,q)
        assert gcd(d,w)==1 and x%d==0 and q%d==0
        qq=q//d
        xx=x//d
        assert gcd(xx,qq*w)==1
        for p in ps:
            if p<=d or gcd(p,q*w)>1: continue
            lhs=((x*pow(p,-1,q*w))%(q*w))*F(1,q*w)
            rhs=((xx*pow(p,-1,qq*w))%(qq*w))*F(1,qq*w)
            assert lhs==rhs
            count[4]+=1
        assert (d,xx) not in layers
        layers[d,xx]=x
        count[5]+=1

mx={}
for z,s,q,b,g in product(*[(F(a),F(b)) for a,b in (
 ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
 ('0','.0054'),('0','.00275'))]):
    H=z+s+q-1
    W=z-g
    Fp=z+s-q
    vals={
       'unmarked off-volume':2*b+F('.0055')+s+H-2*z,
       'flat marked volume':-Fp/2,
       'flat marked floor':(q-2*z)/2,
       'strict middle linear':-Fp/2+F(5,4)*s-F('.3670'),
       'signed repeat/narrow':-Fp/2+F('.0032'),
       'low d lower gap':W-F('.2903'),
       'low d upper gap':F('.2997')-s,
       'full flat both-floor failure':(q+s-3*z)/2,
       'flat atom no wrap':s+H-(s-b+W)
    }
    for k,v in vals.items(): mx[k]=max(mx.get(k,F(-9)),v)
expected={
 'unmarked off-volume':'-.110780','flat marked volume':'-.013670',
 'flat marked floor':'-.008700','strict middle linear':'-.00558625',
 'signed repeat/narrow':'-.010470','low d lower gap':'-.000250',
 'low d upper gap':'-.000190','full flat both-floor failure':'-.0035825',
 'flat atom no wrap':'-.129165'
}
for k,v in expected.items(): assert mx[k]==F(v),(k,mx[k],F(v))
print("finite checks",count)
print("exact corner maxima",{k:float(v) for k,v in mx.items()})
