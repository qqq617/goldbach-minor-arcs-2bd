from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from cmath import exp, pi
def e(x):return exp(2j*pi*float(x%1))
P=(5,7,11,13); Q=prod(P)
for b,g,eta in product(range(2,20),[1,5,7,11,13],(-1,1)):
    if gcd(b,Q)>1:continue
    # Allow (g,Q)>1 in these artificial extension terms.
    A={5:1,7:-2,11:-1,13:2}
    B=sum(A[p]*(Q//p) for p in P)
    vals=[]
    for outside in (11,13):
        M=Q//outside
        rhs=sum(e(F(-eta *j* B*pow(M,-1,b),b)) for j in range(b) if gcd(j,b)==1)
        direct=sum(e(F(-eta *j*(A[outside]+outside*sum(A[p]*pow(p,-1,b)
                    for p in P if p!=outside)),b)) for j in range(b) if gcd(j,b)==1)
        assert abs(rhs-direct)<1e-8
        vals.append(rhs)
    assert abs(vals[0]-vals[1])<1e-8
for v,u,l,k in product(P,(17,19,23),(2,3,4),(-5,-2,1,4)):
    assert (v*k*pow(l*Q,-1,u)-k*pow(l*(Q//v),-1,u))%u==0
z,s,q=map(F,(".29005",".300185",".5625"))
assert z/2+2*s+F(5,2)*q-F("1.5")-F(".652")==F("-.000355")
print("inverse row gcd rotation (artificial g nonunit), reduced factors and corner: -0.000355")
