from fractions import Fraction as F
from itertools import product
from math import gcd

C=dict(nonzero=0, d_unit=0, signed=0, divisor=0)
for d in (4,6,8,9,10,12,15,16,18,21,24,25,27,35,49,77,121,143):
    for nu in range(-d+1,d):
        if nu==0:
            continue
        for C0,q,gamma0 in product((1,2,5,11,13),(149,151,157),(1,163)):
            if gcd(C0*q*gamma0,d)!=1:
                continue
            v=(C0*nu*pow(q,-1,d))%d
            om0=(gamma0*q*v)%d
            assert v!=0 and om0!=0
            for j in (-3,-1,0,1,7):
                omega=om0+d*j
                assert omega and omega%d==om0 and gcd(om0,d)==gcd(nu,d)
                for b,a in ((-247,-1),(-3,0),(1,1),(2,7),(5,-3),(101,2)):
                    assert omega-d*b*a
                    C["nonzero"]+=1

for d in (4,8,9,12,18,25,27,49,77,121):
    for b,p,pp,k,kp in product((-39,-11,-3,-1,1,2,5,9,31),(127,131),(127,131),
                              (-13,-2,1,3,9),(-7,-3,1,8,11)):
        if gcd(b,d*p*pp)!=1:
            continue
        C["d_unit"]+=1
        D=k*pp-kp*p
        if D%b:
            continue
        delta=D//b
        for om0 in (1,d-1,d//2):
            P=abs(d*b)
            direct=F(-om0*(k*pow(p,-1,P)-kp*pow(pp,-1,P)),d*b)
            folded=F(-om0*delta*pow(p*pp,-1,d),d)
            assert (direct-folded)%1==0
            C["signed"]+=1
        if p!=pp:
            assert delta and gcd(delta,p*pp)==1
            for y in (-10,-1,0,1,20):
                C1=7*p*pp*y+3*delta
                assert C1 and C1%p and C1%pp
                C["divisor"]+=1
print(C)
