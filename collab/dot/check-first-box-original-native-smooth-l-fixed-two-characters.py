"""Check local projectors, character convolution, and exact scale endpoints."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi, sqrt

def ch(p,g,j):
    values=[0]*p
    for k in range(p-1):
        values[pow(g,k,p)] = exp(2j*pi*j*k/(p-1))
    assert all(values[1:])
    return values

def e(p,a):
    return exp(2j*pi*(a%p)/p)

chars={7:ch(7,3,2),11:ch(11,2,5)}
local=0
for p,d,Z in product((5,7,11),(1,2,3),(1,-1,2)):
    if gcd(Z,p)!=1:
        continue
    other=385//p
    ib=pow(other,-1,p)
    for a in range(p):
        hit=0j; raw=0j
        if p==5:
            for l in range(p):
                den=d-l
                if not den%p:
                    continue
                hit+=e(p,a*ib*l)*(e(p,Z*ib*pow(den,-1,p))+1/(p-1))
            for g in range(1,p):
                raw+=e(p,ib*(-a*g+Z*pow(g,-1,p)))
            raw=e(p,ib*a*d)*(raw+sum(e(p,-a*ib*x) for x in range(1,p))/(p-1))
        else:
            chi=chars[p]
            tau=sum(chi[x].conjugate()*e(p,x) for x in range(p))
            for l in range(p):
                den=d-l
                if not den%p:
                    continue
                hit+=tau/(p-1)*e(p,a*ib*l)*chi[(Z*ib*pow(den,-1,p))%p]
            raw=e(p,ib*a*d)*tau/(p-1)*chi[(Z*ib)%p]*sum(
                e(p,-a*ib*x)*chi[pow(x,-1,p)] for x in range(1,p))
        assert abs(hit-raw)<1e-8
        if a==0:
            assert abs(hit)<1e-8
        local+=1

m=77
values=[chars[7][x%7]*chars[11][x%11] for x in range(m)]
for b in range(m):
    amp=abs(sum(values[z]*e(m,-b*z) for z in range(m)))
    assert abs(amp-(sqrt(m) if gcd(b,m)==1 else 0))<1e-8

pairs=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
       (".499950",".500000"),(".499950",".500000"),
       (".062450",".062500"),(".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in pairs)))
rows=[]
for n,d,j,pi_,po,ei,eo in corners:
    P=d+j; J=eo-j; R=po-d; S=J+R; I=ei-j+pi_-d
    H=P+I+S+n-1; B=F(".150")
    rows.append((H-I,H-(I+B)/2,H-(n+R)/2,H+B-I,H+I-n-R))
want=tuple(map(F,("-.177450","-.0711075","-.0948825","-.027450","-.012315")))
assert tuple(max(x[k] for x in rows) for k in range(len(want)))==want
print(local,"finite CRT Fourier rows,",m,"convolution eigenvalues,",len(corners),"overt exact corners")
