#!/usr/bin/env python3
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product

n=0
for d,m,x,f in product(range(1,25),range(-7,8),range(1,20),range(1,14)):
    if m==0 or d%f or gcd(m,f)!=1: continue
    g=gcd(x,d); a=gcd(m,d//g); c=d//(a*g)
    xp=x//g; nn=m//a
    assert gcd(xp,c)==gcd(nn,c)==1 and gcd(a,f)==1
    assert lcm(f,a*g)==a*lcm(f,g)
    assert F(f*g,lcm(f,a*g))==F(gcd(f,g),a)
    n+=1
assert F('.0085')+F('.290300')/2+F('.300185')/8-F('.289950')/4-F('.1340')/4-F('.027340')/4-3*F('.1130')/4==F('-.006399375')
assert F('.1543425')-F('.289950')/2-F('.1130')/2==F('-.0471325')
print(n,'actual conductor and principal divisor records; exact GRH corner')
