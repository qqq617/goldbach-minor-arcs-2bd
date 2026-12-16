"""Check character-place algebra and exact exponents; not a GRH test."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi

u=11
log={pow(2,j,u):j for j in range(u-1)}
def chi(j,x):
    return exp(2j*pi*j*log[x%u]/(u-1)) if x%u else 0j
cases=0
for j,m,d in product(range(1,u-1),range(-20,21),range(-20,21)):
    assert abs(chi(j,m*d)-chi(j,m)*chi(j,d))<1e-13
    if gcd(m,u)>1:
        assert chi(j,m*d)==0
    cases+=1
eps1,eps2=F(".0212"),F(".15")
G0,G1,delta=F(".2895"),F(".29010"),F(".0025")
worst=[F(-1)]*4
margin=F(100)
for z,s,q in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    v,f,h=1-z-q,z+s-q,z+s+q-1
    k,D0=h+2*s,h+2*s-G1
    margin=min(margin,D0-eps2-s-F(".0027"))
    nonprin=F(3,2)*q+F(7,2)*s-z-1-2*G0
    proj=s-z+q+delta-2*G0
    vals=(nonprin-F(3,2)*eps1,proj-eps1,1+s-2*z-2*G0-eps2,-f+delta*2+eps1/2)
    worst=[max(a,b) for a,b in zip(worst,vals)]
assert margin == F(".00933")
assert worst==[F("-.0063525"),F("-.024965"),F("-.008715"),F("-.01174")]
print(f"{cases} character rescaling checks; nonprimitive ray margin {float(margin)}")
print("Worst signed mid / projection / raw large / Gauss constant: "
      +", ".join(str(float(x)) for x in worst))
