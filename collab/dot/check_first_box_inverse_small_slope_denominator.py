from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
def e(x): return exp(2j*pi*float(x%1))
ps=(5,7,11,13); p,q,qp,pp=ps; M=p*q*qp; Q=M*pp
for b,a,aa,ap,eta in product(range(1,18),(-1,1),(1,2),(-1,2),(-1,1)):
    if gcd(b,Q)>1: continue
    B=Q*(F(a,p)-F(aa,q)+F(1,qp)-F(ap,pp))
    j0=[x for x in range(b) if gcd(x,b)==1]
    local=sum(e(F(eta*j*(ap-pp*(a*pow(p,-1,b)-aa*pow(q,-1,b)+pow(qp,-1,b))),b)) for j in j0)
    target=sum(e(F(j*B,b)) for j in j0)
    assert abs(local-target)<1e-8
    for v,j in product((p,q,qp),j0):
        assert abs(e(F(a*eta*pp*j*pow(b,-1,v),v)-F(a*eta*pp*j,b*v))-e(F(-a*eta*pp*j*pow(v,-1,b),b)))<1e-8
def tau(B): return sum(B%d==0 for d in range(1,B+1))
for B,B0 in product(range(1,28),range(1,21)):
    assert sum(abs(sum(e(F(j*B,b)) for j in range(b) if gcd(j,b)==1)) for b in range(1,B0+1)) <= B0*tau(B)+1e-8
zmax=F(".29005"); qmax=F(".5625")
assert F(".022")+zmax+3*qmax-2==F("-.00045")
print("inverse-row reduced denominator, reciprocal shift, Ramanujan mass and exponent: -0.00045")
