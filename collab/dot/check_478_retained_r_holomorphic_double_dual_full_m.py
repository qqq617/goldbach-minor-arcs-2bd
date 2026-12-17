#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
C=(146161,147033,147325,499179,60769,147650)
ROWS=((7200,0,-48320,-7693376),(7800,1000,-61120,-7642176),
      (8500,2000,-54720,-7571776),(9200,3000,-48320,-7501376))
# Inverse test Z^25/32; good layer V²(1+Ω+Ω^-1) costs one
# small-Z reciprocal, layer count another. Bad layer only the latter.
LAMBDA=8000
good=(2-F(25,32))*LAMBDA
bad=(1-F(25,32))*LAMBDA
assert (good,bad)==(9750,1750)
l0=cont=-10**9
for dm,zm,goal,ug in ROWS:
    mm=[-10**12]*4
    for sh in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=(x+y for x,y in zip(C,sh))
        nu,q=a+b+c,pi+eta
        f,h=nu-q+s,nu+q+s-10**6
        r=2*s-h
        assert r<s
        for g,d,z in product((0,f),(0,dm),(zm,110000)):
            E=128*(h+2*s-nu-z)-64*f+192*d
            vals=(E+max(0,128*d+64*(g-h+z+good)+32*s),
                  E+max(0,128*(d+r+z)-192*s+64*bad),
                  E,E+64*(g-s+z))
            mm=list(map(max,zip(mm,vals)))
            l0=max(l0,g+r+z-2*s)
            cont=max(cont,-h+z)
    assert mm==[goal]*3+[ug] and goal<0,(dm,zm,mm)
    print((dm,zm),mm)
assert (l0,cont,l0+good,l0+bad)==(-9876,-38087,-126,-8126)
print("small-Z inverse taxes (millionths)",good,bad)
print("L0/U residual, continuous residual, padded largest inverse:",
      l0,cont,l0+good)
