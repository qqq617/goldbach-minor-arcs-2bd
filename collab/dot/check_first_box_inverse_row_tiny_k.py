from fractions import Fraction as F
from itertools import product
from cmath import exp, pi
from math import gcd
def e(x):return exp(2j*pi*float(x%1))
for B,K in product([n for n in range(-29,30) if n], [n for n in range(-17,18) if n]):
    if B*K<0:continue
    vals=[b for b in range(1,abs(K)+1) if K%b==0]
    ram=sum(e(F(a*B,b)) for b in vals for a in range(b) if gcd(a,b)==1)
    assert abs(ram-(abs(K) if B%K==0 else 0))<1e-8
    assert abs(abs(B)/K**2*ram-(B//K if B%K==0 else 0))<1e-8
for u,a,s in product((7,11,13),range(1,7),(-1,1)):
    if a%u==0:continue
    E=sum(e(F(s*a*pow(l,-1,u),u)) for l in range(1,u))
    assert abs(E+1)<1e-9
z,s,q=map(F,(".29005",".300185",".5625"))
assert F(".139")+F(3,2)*z+s+2*q-2==F("-.00074")
print("inverse-row tiny K: both signs, exact divisor reassembly and corner -0.00074")
