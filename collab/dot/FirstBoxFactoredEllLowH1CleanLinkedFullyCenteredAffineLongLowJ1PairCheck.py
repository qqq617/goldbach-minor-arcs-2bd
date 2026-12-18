#!/usr/bin/env python3
"""Finite coupled coordinates, exact digit IE, and original low-J1 corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def main():
    n_coord=n_dual=n_gate=n_zeros=n_nonint=0
    for q,p in ((17,19),(23,31),(41,47)):
        for L,J in ((F(5),F(2)),(F(7),F(3)),(F(9),F(4))):
            for theta,R0 in ((F(1,5),F(-1,4)),(F(-1,7),F(4,7)),(F(0),F(0))):
                full=zq=zp=zz=both=0
                for r,k in product(range(-2*q,2*q+1),range(-2*p,2*p+1)):
                    x,y=F(r,q),F(k,p)
                    s=L*(x-y-R0); h=J*(y-theta)
                    assert x==R0+theta+s/L+h/J and y==theta+h/J
                    n_coord+=1
                    if abs(s)>1 or abs(h)>1:continue
                    full+=1; zq+=int(r%q==0); zp+=int(k%p==0)
                    zz+=int(r%q==0 and k%p==0)
                    both+=int(r%q!=0 and k%p!=0)
                    for dq,dp in ((1,-2),(-3,5),(0,7)):
                        assert dq*x+dp*y==dq*(R0+theta)+dp*theta+dq*s/L+(dq+dp)*h/J
                        n_dual+=1
                assert both==full-zq-zp+zz
                n_gate+=1
                n_zeros+=zq+zp+zz
        for a,c in product(range(-15,16),range(-11,12)):
            if c==0 or a%c==0 or gcd(c,p*q)!=1:continue
            bq=(-a*pow(c,-1,q))%q
            bp=(a*pow(c,-1,p))%p
            for i,j in product(range(-2,3),repeat=2):
                yq=bq+q*i;yp=bp+p*j
                assert (a+c*yq)%q==0 and (a-c*yp)%p==0
                assert a+c*yq and a-c*yp
                n_nonint+=1
    tags=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903"))
    z1=z2=-1
    for s,z,q,B in product(*(tuple(map(F,row)) for row in tags)):
        f=z+s-q
        for K in (s/2,z+q+s-1):
            line=s-B+(s-K)/2-(z+f)/4
            z1=max(z1,line-F(".0360")/2)
            z2=max(z2,s-B-f/4-F(".0360")/4)
    assert z1==F('-.012065')
    assert z2==F('-.00562375')
    assert F('-.0054')-z2==F('.00022375')
    print('coordinate, transform, gates, zeros, carriers',n_coord,n_dual,n_gate,n_zeros,n_nonint)
    print('powers',z1,z2)
if __name__=='__main__': main()
