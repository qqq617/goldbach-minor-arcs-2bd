#!/usr/bin/env python3
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd

C=(146161,147033,147325,499179,60769,147650)
maxima=[-10**9]*4
for off in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(n+x for n,x in zip(C,off))
    nu,q=a+b+c,pi+eta
    f,h=nu-q+s,nu+q+s-10**6
    r0=2*s-h
    for g,d,z in product((28000,f),(0,21500),(0,110000)):
        E=128*(h+2*s-nu)+64*d-64*g+14*(f-g)-50*z
        Eh=128*(h+2*s-nu-z)-64*f+64*d
        maxima=list(map(max,zip(maxima,(3*f-r0,2*f-h,E,Eh))))
assert maxima==[-62430,-91625,-38622,-54720],maxima
ray_count=pairs=0
for d,X,Y in product(range(2,36),(3,5,9,15),(3,6,11,18)):
    rows=defaultdict(list)
    for x,y in product(range(X,2*X+1),range(Y,2*Y+1)):
        if gcd(x,y)==1 and gcd(x*y,d)==1:
            rows[x*pow(y,-1,d)%d].append((Fraction(x,y),x,y))
    for nums in rows.values():
        nums.sort()
        assert len(nums)<=1+8*X*Y//d
        for (a,x,y),(b,x2,y2) in zip(nums,nums[1:]):
            det=x2*y-x*y2
            assert det>0 and det%d==0 and b-a>=Fraction(d,4*Y**2)
            pairs+=1
        ray_count+=1
print("3f−r0, 2f−h, Maaß pole, holomorphic pole:",maxima)
print("finite primitive classes and neighbor checks:",ray_count,pairs)
