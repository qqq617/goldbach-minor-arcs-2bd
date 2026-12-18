#!/usr/bin/env python3
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt
Q=1_000_000
for i,root,want in [(0,1,F(-1167375,10*Q)),(1,1,F(-42910,Q)),
                    (0,0,F(-190565,Q)),(1,0,F(-1167375,10*Q))]:
    E=max(F((4+i+root)*s+g-Q,2*Q) for s,g in
          product((147645,147655),(27200,28250)))
    assert E==want and E<0,(i,root,E,want)
    print(i,root,E)
for ell in (2,3,5,7,101):
    r=ell**(-0.5)
    for q1,q2,q3 in product(range(5),repeat=3):
        alpha,beta,z=(exp(2j*pi*q/5) for q in (q1,q2,q3))
        x,y=r*alpha*z,r*beta*z
        gen=(1-r*r*x*y)/((1-x)*(1-y))
        v=1+2*((gen-1)/(1+r*r)).real
        exact=(1-r*r)*((1+r*r)**2-abs(x+y)**2)
        exact/=((1+r*r)*abs((1-x)*(1-y))**2)
        assert abs(v-exact)<1e-10
        assert v+1e-10>=(1-r*r)**3/((1+r*r)*(1+r)**4)
print("All strict native corners and tested finite symbol identities.")
