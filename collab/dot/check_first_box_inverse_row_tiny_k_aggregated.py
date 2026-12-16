from fractions import Fraction as F
from cmath import exp,pi
from itertools import product
def e(x): return exp(2j*pi*float(x%1))
def h(Q,u,K,I,A=1):
    if K%u==0 or Q%u==0:return 0
    return sum(e(F(-A*K*pow(l*Q,-1,u),u)) for l in I)+F(len(I),u-1)
I=[-2,-1,1,2]
for u,K in product((7,11,13,17),range(-20,21)):
    vals=[h(Q,u,K,I) for Q in range(u)]
    assert abs(sum(vals))<1e-8
    want=0 if K%u==0 else len(I)-F(len(I)**2,u-1)
    assert abs(sum(abs(x)**2 for x in vals)/u-want)<1e-8
for u,v,K in product((7,11),(13,17),(-17,-13,-3,1,7,13)):
    assert abs(sum(h(Q,u,K,I)*h(Q,v,K,I).conjugate() for Q in range(u*v)))<1e-8
z,s,q=map(F,(".29005",".300185",".5625"))
assert F(".298")+z/2+s/2+F(5,2)*q-2==F("-.0006325")
print("aggregated inverse-row tiny K: local variance, CRT exact mean, corner -0.0006325")
