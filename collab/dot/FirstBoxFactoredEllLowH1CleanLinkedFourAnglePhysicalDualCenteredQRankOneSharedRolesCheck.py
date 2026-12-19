"""Exact shared role local pattern checks; same covenant, no signed deletion."""
from fractions import Fraction as F
from itertools import product

primes=(11,13,17,19,23,29)
angles=range(-3,4)
local=equal=unequal=patterns=0
d,c,A0=6,2,1
for p in primes:
    for h,a,z,zz in product(range(-2,3),(-5,-2,-1,1,2,5),angles,angles):
        u=(d*h-A0-d*a*c*z)%p==0
        v=(d*h-A0-d*a*c*zz)%p==0
        assert (d*h-A0-d*a*c*z)%d!=0
        assert not(u and v) or z==zz
        local+=1
        if z==zz: equal+=1
        else: unequal+=1
        for e,ee in product((0,1),repeat=2):
            expanded=(F(u) if e else -F(1,p))*(F(v) if ee else -F(1,p))
            if z!=zz and e and ee:
                assert not expanded
            if e+ee<2:
                assert abs(expanded)<=F(1,p)**(2-e-ee)
            patterns+=1
all_patterns=list(product(product((0,1),repeat=4),repeat=2))
assert len(all_patterns)==256
assert (F(".0085")-F(".1340"))/2+F(".1500925")/4==F("-.025226875")
print(local,equal,unequal,patterns,len(all_patterns))
