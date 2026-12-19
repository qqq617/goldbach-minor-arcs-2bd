#!/usr/bin/env python3
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product,combinations
P=[a*b*c for a,b,c in combinations((7,11,13,17,19,23),3)]
wrap=tot=0
shared=set()
for p,q in product(P,repeat=2):
    g=gcd(p,q);r=p//g;s=q//g;Q=lcm(p,q)
    shared.add(sum(1 for v in (7,11,13,17,19,23) if g%v==0))
    for a,b in product((1,2,3,p-3,p-2,p-1),(1,2,3,q-3,q-2,q-1)):
        if gcd(a,p)>1 or gcd(b,q)>1 or a*q==b*p:continue
        z=F(a,p)-F(b,q)
        t=(z+F(1,2)).numerator//(z+F(1,2)).denominator
        D=a*s-b*r;Dc=D-t*Q
        assert D and Dc and abs(2*Dc)<=Q
        assert (s-Dc*pow(a,-1,r))%r==0
        assert ((a*s-Dc)//r-b)%q==0
        assert (a*s-Dc)%r==0
        wrap+=t!=0;tot+=1
assert shared=={0,1,2,3}
assert F('-.0278275')-F('.006835')+F('.1100')/4==F('-.0071625')
assert F('.0051425')-F('.006835')-F('.0170')/4==F('-.0059425')
print(tot,wrap,len(shared),'candidate reconstructions, actual wraps, shared-subset types')
