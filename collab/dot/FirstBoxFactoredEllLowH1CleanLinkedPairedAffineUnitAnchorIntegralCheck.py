#!/usr/bin/env python3
"""Three-angle primitive-anchor integral carrier and normalized corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    rr=(13,17,19,23)
    M=13*17*19*23
    n_phase=n_read=n_y0=n_floor=0
    for d,p in product((3,5,7,11),rr):
        M1=M//p
        for z in (1,2,5):
            if gcd(z,d)>1:continue
            for v in range(-12,13):
                if not v:continue
                for nu in range(-2*d,2*d+1):
                    assert (-p*v*29*nu*pow(z*M,-1,d))%d==(-v*29*nu*pow(z*M1,-1,d))%d
                    n_phase+=1
                beta=(29*v*pow(z*M1,-1,d))%d
                for y in range(-2*d,2*d+1):
                    carrier=z*M1*y-29*v
                    assert carrier and ((carrier%d==0)==(y%d==beta))
                    n_read+=1
                    if y==0:n_y0+=1
    for Y,p in product((F(1,7),F(3,5),F(4,3),F(13),F(1000)),(13,17,19,23)):
        assert 2*int(Y/p)<=2*Y/p
        n_floor+=1
    tags=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903"),("0",".0085"))
    e0=e1=-1
    for s,z,q,B,h in product(*(tuple(map(F,row)) for row in tags)):
        f=z+s-q
        k=z+s+q-1
        e0=max(e0,(k+h-s)/2)
        e1=max(e1,k-(B+f)/2)
    assert e0==F('-.069475') and e1==F('-.0060825')
    print('phase, readback, y=0, endpoints',n_phase,n_read,n_y0,n_floor)
    print('powers',e0,e1)
if __name__=='__main__':main()
