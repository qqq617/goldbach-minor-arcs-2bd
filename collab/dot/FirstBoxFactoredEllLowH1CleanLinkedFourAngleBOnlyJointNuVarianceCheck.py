#!/usr/bin/env python3
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product

p=(11,13,17,19,23,29)
P=[p[0]*p[1]*v for v in p[2:]]+[p[0]*p[2]*p[3],p[1]*p[4]*p[5]]
rt=off=crt=0
for a,b,d,i,j,nu in product(P,P,(5,7,8,9,25),(1,2,3,7,19),(1,3,5,9,23),(-4,-1,1,3)):
    if gcd(a*b*d,31*37)>1 or gcd(d,a*b)>1 or gcd(i,a)>1 or gcd(j,b)>1:continue
    Ah,Z=31,37;w=Ah*nu*pow(Z,-1,d)%d
    lhs=F((i*w*pow(d,-1,a))%a,a)
    rhs=F(i*w,d*a)-F((i*w*pow(a,-1,d))%d,d)
    assert (lhs-rhs).denominator==1
    Q=lcm(a,b);D=i*(Q//a)-j*(Q//b)
    assert (i*pow(a,-1,d)-j*pow(b,-1,d)-D*pow(Q,-1,d))%d==0
    rt+=1
    if not D:continue
    assert D%Q and gcd(Ah,Q)==1
    for y in (-8,-1,0,2,7):
        C=Z*Q*y-Ah*D
        assert C and (C%d==0)==(y%d==(Ah*D*pow(Z*Q,-1,d))%d)
        for eta in (1,2,3,5,8,9,25):
            if d%eta==0 and C%d==0:
                assert (Z*Q*y-Ah*D)%eta==0
                crt+=1
        off+=1
sig,B,ft=map(F,('.300185','.2899','.027340'))
assert (sig-B)/2-F('.0170')/4-ft/4==F('-.0059425')
assert F('.5624')-F('.300185')-F('.00275')-F('.2500')==F('.009465')
print(rt,off,crt,'real reciprocal folds, true overlap carriers, η restrictions')
