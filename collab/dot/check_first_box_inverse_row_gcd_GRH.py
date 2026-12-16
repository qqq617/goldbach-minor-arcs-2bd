from fractions import Fraction as F
from cmath import exp, pi
from itertools import product
def e(x):return exp(2j*pi*float(x%1))
for u,base in [(5,2),(7,3),(11,2),(13,2)]:
    log={pow(base,j,u):j for j in range(u-1)}
    assert len(log)==u-1
    for l,g,p,q,k in product(range(1,min(u,4)),repeat=5):
        d=(l*g*p*q*pow(k,-1,u))%u
        main=sum(e(F(t*log[d],u-1)) for t in range(1,u-1))/(u-1)
        assert abs(main-(int(d==1)-F(1,u-1)))<1e-10
z,s,q=map(F,(".29005",".300185",".5625"))
assert z+F(3,2)*s+3*q-F(5,2)==F("-.0721725")
assert F(".291")-z==F(".00095")
print("inverse row double character gate and strict corners: -0.0721725, g/u margin 0.00095")
