#!/usr/bin/env python3
"""Exact common-address B-only Poisson finite identities and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def phase(x,m):return F(x%m,m)
ph=xy=uniq=zero=0
right=(13,17)
P=13*17
for kap,d1,eta,di,dj,n in product((1,2,3,4),(1,5,8,9),(1,2,3,5,8),(-4,-2,1,3),(-3,-1,2,4),range(-24,25)):
    d=kap*d1
    if d%eta or gcd(d*di*dj*n,P)>1: continue
    k3=n*pow(d*eta*di*17,-1,13)%13
    k4=n*pow(d*eta*dj*13,-1,17)%17
    assert (d*eta*(17*k3*di+13*k4*dj)-n)%P==0
    ud=(17*pow(17,-1,13)*pow(di,-1,13)+13*pow(13,-1,17)*pow(dj,-1,17))%P
    th=n*pow(kap*eta,-1,P)*ud%P
    assert gcd(th,P)==1
    assert (th*kap*eta*di-n)%13==0 and (th*kap*eta*dj-n)%17==0
    for q,w0,x in product((19*23,19*29,23*31),range(d1),(-9,-1,0,2,7)):
        w=w0+d1*x
        v0=w0*pow(q,-1,d1)%d1
        assert (q*v0-w0)%d1==0
        assert phase(w*(17*k3+13*k4),P)==phase(th*(x+w0*pow(d1,-1,P)),P)
        if w%q==0:
            v=w//q
            assert v%d1==v0
            xy+=1
        if w==0:
            assert not w0 and not x
            zero+=1
        ph+=1
    uniq+=1
cs=[]
for z,q,sig,B in product(*[(F(a),F(b)) for a,b in [('.28995','.29005'),('.5624','.5625'),('.29989','.300185'),('.2899','.2903')]]):
    k=z+q+sig-1
    cs.append(sig/2+k/4-3*B/4)
assert max(cs)==F('-.02914875')
assert F('.5624')-F('.300185')-F('.00275')==F('.259465')
# Symbolic positive factors at a simple representative scale.
S,K,X,E,kap,eta=map(F,(37,7,265,770,5,3));L=S/K
Tx=kap*S**4/X
sq=(X/(kap*S**2))**2*Tx*S**4*(S*L)**2
assert sq/(S**2*X*L**2)**2==K*K/(kap*X)
print(ph,xy,uniq,zero,len(cs),"phase, actual fibers, unit frequencies, origins, corners",max(cs))
