"""Exact reduced numerator readback and closed-frame exponents."""
from fractions import Fraction as F
from itertools import product
from math import gcd

recovered=0
for p1,p2,V1,V2 in product((5,7),(5,7),(251,257),(263,269)):
    if p1==p2:
        continue
    s1,s2=p1*V1,p2*V2
    assert gcd(s1,s2)==1 and 2*25*17<min(s1,s2)
    samples={}
    for pp,h1,h2 in product((11,13,17),range(-25,26),range(-25,26)):
        if gcd(h1,s1*pp)!=1 or gcd(h2,s2*pp)!=1:
            continue
        kappa=h1*s2-h2*s1
        assert kappa and gcd(kappa,s1*s2)==1
        if kappa%pp==0:
            k=kappa//pp
            assert k not in samples and gcd(k,s1*s2)==1
            samples[k]=(pp,h1,h2)
            recovered+=1
assert recovered==3020

corners=[]
for y,d,a,pi,po,ei,eo in product(
    (F(".25995"),F(".26005")), (F(".199815"),F(".20006")), (F(0),F(".00262")),
    (F(".49995"),F(".5")), (F(".49995"),F(".5")),
    (F(".06245"),F(".0625")), (F(".06245"),F(".0625")),
):
    ji,jo=ei-a,eo-a
    ri,ro=pi-d,po-d
    si,so=ji+ri,jo+ro
    ell=d+a
    h=ell+si+so+y-1
    k0=F(".527")
    kp,ku,kv=h+si-jo,h+si-y,h+si-ro
    corners.append((
        ri+2*h-2*si,ji+jo-h,y-ell-jo,h+si-y-ro,
        k0/2+h/2+so/2-3*si/2,k0+h/2-y-(si+so)/2,
        h+3*ro/2-si-so,h+ro/2+kp/2-y-so,
        h/2+so-si-(y+ro)/2,(h+ku-y-ro)/2,
        jo+h/2-si,(h+kv)/2-y,
    ))
want=tuple(map(F,(
    "-.054715","-.059790","-.002215","-.012315",
    "-.005035","-.001635","-.0872375","-.0446975",
    "-.187450","-.043565","-.207395","-.043565",
)))
assert tuple(max(row[i] for row in corners) for i in range(len(want)))==want
print(recovered,"unique quotient labels;",len(corners),"exact corners")
