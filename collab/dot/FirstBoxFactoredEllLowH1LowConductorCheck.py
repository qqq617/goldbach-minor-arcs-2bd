#!/usr/bin/env python3
"""Exact finite and power checks for the near-wavelength low-conductor piece."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

ct=[0]*5
def leg(x,p):
    if x%p==0: return 0
    return 1 if pow(x%p,(p-1)//2,p)==1 else -1
def c4(x):
    return 0 if x%2==0 else (1 if x%4==1 else -1)
def c8(x):
    return 0 if x%2==0 else (1 if x%8 in (1,7) else -1)
cases=[(4,c4),(8,c8),(12,lambda x:c4(x)*leg(x,3)),
       (15,lambda x:leg(x,3)*leg(x,5)),(35,lambda x:leg(x,5)*leg(x,7))]
for q,c in cases:
    assert sum(c(x) for x in range(q))==0
    for a,ell,t in product(range(1,11),range(1,12),range(-6,7)):
        d=lcm(a,ell)
        y=d*t
        assert y%a==y%ell==0 and c(y)==c(d)*c(t)
        if gcd(d,q)>1:
            assert c(y)==0
            ct[0]+=1
        else: ct[1]+=1
    for r in range(q):
        correlation=sum(c(x)*c(x+r) for x in range(q))
        def mu(n):
            v=1
            p=2
            while p*p<=n:
                if n%p==0:
                    n//=p
                    if n%p==0: return 0
                    v=-v
                p+=1
            return -v if n>1 else v
        ramanujan=sum(d*mu(q//d) for d in range(1,q+1) if q%d==r%d==0)
        assert correlation==ramanujan
        ct[2]+=1

for W,f,D,q,J,ell in product(range(20,25),range(1,4),range(1,9),range(2,9),
                              range(1,6),range(1,6)):
    M=F(W,f*D*q)
    if ell>M: continue
    Y=F(W,J)
    assert F(q*ell,1)/Y<=F(J,f*D)
    assert F(q*D,W)**2*f*min(F(1),F(J,f*D))<=F(J*q,W)
    ct[3]+=1

corner={}
for z,s,q in product(*[(F(a),F(b)) for a,b in (
     ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'))]):
    B=F('.2899')
    f=F('.2160')
    off=(5*s-3*z)/4-3*B/4+f/4
    diag=q/2+5*s/4-F(1,2)-3*B/4+f/4
    corner['off']=max(corner.get('off',F(-20)),off)
    corner['diag']=max(corner.get('diag',F(-20)),diag)
    ct[4]+=1
assert corner=={'off':F('-.00565625'),'diag':F('-.00694375')}
assert max(corner.values())<F('-.0054')
print("finite checks",ct)
print("exact corners",{k:float(v) for k,v in corner.items()})
