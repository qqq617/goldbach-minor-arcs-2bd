#!/usr/bin/env python3
"""Exact last-prime resultant, parallel lattice content, and scale split."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def ds(n):return [d for d in range(1,n+1) if n%d==0]
def slope(v,p,z):return (v[0]-z*v[1])%p==0

resultants=nonzero=parallel=ux=0
for f,p,r,xi,R,X,z in product((6,10,15),(7,11,13),range(-4,5),range(1,6),
                           range(-3,4),range(-3,4),range(-4,5)):
    if gcd(f*xi,p)!=1 or gcd(r,f*xi)!=1:continue
    if (r+f*xi*z)%p or (R+X*z)%p:continue
    D=X*r-f*xi*R
    assert D%p==0
    resultants+=1
    if D:nonzero+=1

for Q,Qp,f,r,xi,z0,z1 in product(((5,7),(5,13)),((11,17),(7,19)),
                                    (6,10,21),(-3,-1,1,2,3),(1,2,3),
                                    (-2,0,2),(-3,1,3)):
    Qn=prod(Q);Qpn=prod(Qp)
    if gcd(Qn,Qpn)>1 or gcd(f,Qn*Qpn)>1 or gcd(r,f*xi)>1 or gcd(xi,Qpn)>1:continue
    v=(-r,f*xi)
    zs={p:-r*pow(f*xi,-1,p)%p for p in Qp}
    zs.update(dict(zip(Q,(z0,z1))))
    k=prod(p for p in Q if not slope(v,p,zs[p]))
    w=(k*v[0],k*v[1])
    assert all(slope(w,p,zs[p]) for p in Q+Qp)
    assert gcd(*w)==k and Qn%k==0
    for q in Q+Qp:
        if k%q==0:
            u=(w[0]//q,w[1]//q)
            assert not all(slope(u,p,zs[p]) for p in Q+Qp)
    for d in (6,10,21,22,26,30,77,121):
        if gcd(k,d)==1:
            for G in ds(d):
                assert (w[1]%G==0)==(v[1]%G==0)
                ux+=1
    parallel+=1

S=F('.299890');U=F('.300185');Te=F('.290050')
ET=2*F('.0085')+2*F('.290300')+F(5,2)*U
assert ET==F('1.3480625')
assert F('.1340')+2*F('1.3577')-ET-5*U==F('.0004125')
assert F('.0873425')+(F('.670110')+F('1.3577')-8*S)/4==F('-.0054850')
assert F('.1543425')+(F('.670110')+F('1.3577')+F('.0210')-F('.289950')-8*S)/4==F('-.0057225')
assert F('.1543425')+(F('.6700')+F('1.350')+F('.042')-F('.289950')-8*S-F('.147155'))/4==F('-.03921375')
assert F('.0873425')+(F('.6700')+F('1.350')+F('.021')-8*S-F('.147155'))/4==F('-.03897625')
assert F('.021')+(F('.970')+Te)/2==F('.651025')
assert F('.0873425')+(F('.651025')+F('1.350')+F('.021')-8*S)/4==F('-.00693125')
assert F('.1543425')+(F('.651025')+F('1.350')+F('.042')-F('.289950')-8*S)/4==F('-.00716875')
print(resultants,nonzero,parallel,ux)
