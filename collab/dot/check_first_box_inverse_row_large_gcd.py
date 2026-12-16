from fractions import Fraction as F
from cmath import exp, pi
from itertools import product
from math import gcd, prod
def e(x):return exp(2j*pi*float(x%1))
for u,K,A,L,Q,d in product((17,19),(1,2,3,-2),(19,23),(1,2,4),[5*7*11*13],[1,5,7,5*7]):
    if gcd(A*K*L*Q,u)!=1:continue
    a=A*K*pow(L*(Q//d),-1,u)%u
    assert gcd(K,Q)==1 and any(Q%d0==0 and d%d0 and A*K%d0 for d0 in (5,7,11,13))
    for b in range(u):
        coeff=sum((e(F(-a*s,u))+F(1,u-1))*e(F(-b*s,u)) for s in range(1,u))/u
        assert abs(coeff-(0 if b==0 else int((a+b)%u==0)-F(1,u-1)))<1e-8
for K,X,p in product(range(-25,26),range(-45,46),(5,7,11)):
    if not K or K%p==0 or X%p or X%K==0:continue
    g=gcd(K,X); K0=K//g; X1=X//g
    assert gcd(g,p)==gcd(K0,p)==1 and X1%p==0 and abs(X1)>=p
    assert (X*pow(K,-1,p)-X1*pow(K0,-1,p))%p==0
s,q=map(F,(".300185",".5625"))
assert 2*s+2*q-1-2*F(".363")==F("-.00063")
print("true inverse-row gcd: exact unit phase, divisibility and normalized corner -0.00063")
