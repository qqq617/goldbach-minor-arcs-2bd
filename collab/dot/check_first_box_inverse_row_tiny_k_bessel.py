from fractions import Fraction as F
from itertools import product
from math import gcd
from cmath import exp, pi
def e(t): return exp(2j*pi*float(t%1))
for p,q,pp,qp in [(7,11,13,17),(11,13,17,19)]:
    D=p*q; DD=pp*qp; Q=D*DD
    for K,r,rr,a,b,aa,bb in product(range(1,6),range(3,12),range(3,12),
                                  (-2,-1,1,2),(-2,-1,1,2),(-1,1),(-1,1)):
        if gcd(K*r*rr,Q)>1: continue
        n=a*q-b*p; nn=aa*q-bb*p
        if (n*DD-r*K)%D or (nn*DD-rr*K)%D: continue
        assert (a*rr-aa*r)%p==(b*rr-bb*r)%q==0
        assert K*r*pow(n,-1,D)%D==DD%D
for u,v,K in product((7,11,13),(11,17,19),range(-4,5)):
    if u==v or not K:continue
    def fun(m,p):
        return e(F(K*pow(m,-1,p),p))+1/(p-1) if m%p else 0
    assert abs(sum(fun(m,u)*fun(m,v).conjugate() for m in range(u*v)))<1e-9
z,s,q=map(F,(".29005",".300185",".5625"))
assert F(".167")+z/2+3*q-2==F("-.000475")
assert 2*(F(".28995")+F(".29989")+F(".5624")-1)-F(".29989")==F(".00459")
print("true inverse-row tiny K Bessel, primitive congruences and strict corners: -0.000475")
