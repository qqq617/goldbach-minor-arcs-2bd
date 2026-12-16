from fractions import Fraction as F
from itertools import product
from math import exp, expm1, gcd, prod

P=(5,7,11,13); Q=prod(P); M=Q//P[-1]
sub=[(prod(p for p,b in zip(P,bits) if b),(-1)**sum(bits)) for bits in product((0,1),repeat=4)]
def R(x): return exp(-1/x)/(x*(-expm1(-1/x)))**2
for lam in (.01,.1,.3,1.,4.,16.,31.7,100.,201.1):
    ie=sum(mu*R(lam/d)/d for d,mu in sub)
    direct=sum(k*exp(-k/lam)/lam**2 for k in range(1,round(80*max(1,lam))) if gcd(k,Q)==1)
    assert abs(ie-direct)<1e-12 and 0.<=R(lam)<=1
    assert ie <= prod(1-1/p for p in P)+sum((1-R(lam/p))/p for p in P)+sum(1/d for d,_ in sub if d not in (1,*P))
for a,b,c,d in product((-2,-1,1,2),repeat=4):
    integer=Q*(F(a,P[0])-F(b,P[1])+F(c,P[2])-F(d,P[3]))
    assert integer.denominator==1 and gcd(integer.numerator,Q)==1
out=tuple(map(max,zip(*[(3*(z+s+q-1)-z-s,4*(z+s+q-1)-z-2*s)
   for z,s,q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625")))])))
assert out==tuple(map(F,("-.13203","-.27948"))),out
print("integer-slope quadrature, coprimality, primitive numerator and exponents:",*[float(x) for x in out])
