#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product

ip=tuple((F(a),F(b)) for a,b in (
    ('.28995','.29005'),('.29989','.300185'),('.5624','.5625')))
def terms(beta,du,dt,rho=None):
    B,U,T=map(F,(beta,du,dt))
    oo=[]
    dd=[]
    for z,s,q in product(*ip):
        o=q/4+s-3*z/4-3*B/4
        d=3*q/4+s-F(1,2)-3*B/4
        if rho is not None:
            o=min(o,(5*s-3*z)/4-3*B/4+F(rho)/4)
            d=min(d,q/2+5*s/4-F(1,2)-3*B/4+F(rho)/4)
        oo.append(o-(U+T)/2+max(T-U,0)/4)
        dd.append(d-(U+3*T)/4+max(T-U,0)/4+max(T-U-s/2,0)/4)
    return max(oo),max(dd)

want=[
 (('.2500','0','.1656',None),('-.0055525','-.044363125')),
 (('.2500','.1606','0',None),('-.0444525','-.00559')),
 (('.2500','0','0','.0965'),('-.00560625','-.00689375')),
 (('.2500','.0500','0','.1500'),('-.01723125','-.00601875')),
 (('.2000','0','.3156',None),('-.0055525','-.044363125')),
 (('.2000','.3104','0',None),('-.0818525','-.00554'))]
for args,targets in want:
    run=terms(*args)
    assert run==tuple(map(F,targets)),(args,run,targets)
    assert max(run)<F('-.0054')
    print(args,tuple(float(x) for x in run))
assert max(terms('.2500','.0500','0'))>=F('-.0054')
assert max(terms('.2500','0','0','.1500'))>=F('-.0054')
