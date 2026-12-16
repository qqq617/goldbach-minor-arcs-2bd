from fractions import Fraction as F
from cmath import exp, pi
from itertools import product
def e(x): return exp(2j*pi*float(x%1))
for u,K,Q,A in product((7,11,13),range(-20,21),(5,17,19),(1,2,3)):
    if Q%u==0 or A%u==0: continue
    row=list(range(1,4))+[u-1]
    original=sum(e(F(-A*K*pow(l*Q,-1,u),u)) for l in row)
    full=sum(e(F(-A*K*pow(l*Q,-1,u),u)) for l in range(1,u))
    center=original-len(row)/(u-1)*full
    assert abs(center-(0 if K%u==0 else original+len(row)/(u-1)))<1e-9
for u,D in product((7,11,13),(1,2,3,4)):
    vals={k:F(k%13+1,97) for k in range(1,250)}
    ex=sum(v*(1 if k%u==0 else F(-1,u-1)) for k,v in vals.items() if k%D==0)
    assert ex==(u*sum(v for k,v in vals.items() if k%(u*D)==0)-sum(v for k,v in vals.items() if k%D==0))/(u-1)
z,s,q=map(F,(".29005",".300185",".5625"))
assert s+3*q-2==F("-.012315") and F(".022")+z+3*q-2==F("-.00045")
print("inverse-row center, progression identity and corners: -0.012315 -0.00045")
