#!/usr/bin/env python3
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import gcd

cases=Counter()
for a,b,px,D1,D2,c0,s,t,zs,r in product([3],[5],[11],[1,3,5,15],[23],
  [211,223,229,233,239,241,251],[17,19],[17,19],range(-3,4),range(-3,4)):
    if s==t or not r or not zs or c0<=px*max(s,t):
        continue
    p0=px*D1
    c=c0*D2
    if gcd(c,p0*s*t)>1:
        continue
    zt=zs-p0*r
    # Force c*zs+A == 0 (p0*s) and c*zt+A == 0 (p0*t).
    A=(-c*zs+p0*s*((c*r)*pow(s,-1,t)%t))%(p0*s*t)
    j=0
    while (A<=0 or gcd(A,c0*D2*px*s*t)>1) and j<300:
        A+=p0*s*t
        j+=1
    if gcd(A,c0*D2*px*s*t)>1 or not A:
        continue
    ks,kt=c0-px*s,c0-px*t  # g=1 finite model
    ys,yt=a*zs,b*zt
    assert (b*ys-a*yt)==a*b*r*p0
    m=a*b*r
    us=(c*ys+A*a)//(p0*s)
    ut=(c*yt+A*b)//(p0*t)
    assert p0*s*us==c*ys+A*a and p0*t*ut==c*yt+A*b
    assert b*s*us-a*t*ut==c*m and us%a==0 and ut%b==0
    Ms,rs=divmod(a*A+ks*D2*ys,px*s)
    Mt,rt=divmod(b*A+kt*D2*yt,px*t)
    assert rs==rt==0 and Ms%a==Mt%b==0
    ms,mt=Ms//a,Mt//b
    assert c0*ms-A==D1*ks*(us//a)
    assert c0*mt-A==D1*kt*(ut//b)
    assert px*s*ms-A==ks*D2*zs and px*t*mt-A==kt*D2*zt
    assert c*zt+A and (c*zt+A)%t==0
    active=ks%a==0
    if active:
        ell=ks//a
        assert (c0*ms-A)//(D1*ell)==us and us%a==0
    second=kt%b==0
    cases[active,second,r>0]+=1
assert all(cases[i,j,z] for i,j,z in product([False,True],repeat=3))
print(sorted(cases.items()),"exact forced signed four-profile records")

mx=[]
for x,y,d,q in product(*(list(map(F,z.split())) for z in [
    '.14995 .15005','.25995 .26005','.199815 .20006','.5624 .5625'])):
    f=x+y+d-q
    h=2*q+f-1
    a=F('.018')
    assert y-h-a>F('.069')
    den=2*q+f+y+a
    assert 1+(f-a)+(y-h-a)+2*h-den==f-3*a
    mx.append(f-3*a)
assert max(mx)==F('-.006240')
print(len(mx),"exact frame corners",max(mx))
