"""Finite cross-denominator masks and exact exponent endpoints."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def finite():
    ps=(5,7,11,13)
    nedge=ndouble=ngcd=ncrt=0
    for p,q in product(ps,repeat=2):
        if p==q: continue
        for d,e in product(range(1,51),repeat=2):
            g=gcd(d,e); k,l=d//g,e//g
            if d%p and e%p==0:
                assert g%p and l%p==0
                assert g<=max(d,e)/p
                nedge+=1
                if e%q and d%q==0:
                    assert g%q and k%q==0
                    ndouble+=1
            if d%p and e%p:
                c=g*k*l
                for a,b,r in ((1,2,3),(-5,7,3),(11,-2,7)):
                    x,y=l*a,k*b
                    assert F(x,c)==F(a,d) and F(y,c)==F(b,e)
                    assert F(x-y,c)==F(a,d)-F(b,e)
                    src=F(r*(a*pow(d,-1,p)-b*pow(e,-1,p)),p)
                    dst=-F(r*(x-y)*pow(p,-1,c),c)+F(r*(x-y),p*c)
                    assert (src-dst).denominator==1
                    ncrt+=1
            ngcd+=1
    return nedge,ndouble,ngcd,ncrt

def corners():
    rows=[]
    for z,s,q,g in product(map(F,(".28995",".29005")),
                           map(F,(".29989",".300185")),
                           map(F,(".5624",".5625")),
                           map(F,(".2895",".29010"))):
        h=z+s+q-1; v=s-h; p=q-s; d=h+2*s-g; U=d+3*s-g
        def norm(E): return z+(p+z+s+E)/2-(2*z+4*s+2*v)
        rows.append((norm(2*U+F("5.5")*v-h-s/2),norm(2*U+5*v-h-s),
                     d-F(".175")-s, U-s-2*s))
    m=tuple(max(t) for t in zip(*rows))
    assert m[:3]==tuple(map(F,("-.03060625","-.14254","-.01158"))),m
    assert min(r[3] for r in rows)>F(".17")
    return tuple(map(float,m[:3])),float(min(r[3] for r in rows))

if __name__=="__main__":
    print("cross, double, gcd and CRT:", finite())
    print("exact extrema and min (U/S)/S² exponent:", corners())
