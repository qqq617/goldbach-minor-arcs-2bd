#!/usr/bin/env python3
"""Exact common-right locks, signs of the two orientations and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def inv(a,p): return pow(a,-1,p)
def U(p): return [x for x in range(p) if gcd(x,p)==1]
def corners():
    C=list(product(*(list(map(F,L)) for L in [
      (".28995",".29005"),(".29989",".300185"),(".5624",".5625")])))
    def ep(z,s,q):
        k=z+s+q-1
        return [k-s,3*k-z-2*s,2*k-(q-s)-s]
    got=[max(ep(*p)[i] for p in C) for i in range(3)]
    assert got==list(map(F,("-.147450","-.432215","-.257030")))
    print("exact corners:",*[float(t) for t in got])

def finite():
    orientations=locks=nonzero=zero=0
    for d,p in product((5,7,11),(8,9,12,25)):
        if gcd(d,p)>1: continue
        j=d*p
        A=next(a for a in (3,13,17) if gcd(a,j)==1)
        ps=[r for r in (7,11,13,17,19,23) if gcd(r,j)==1]
        for x,h,r,rp in product(U(j),range(-4,5),ps,ps):
            if r==rp or gcd(x+h,j)>1: continue
            xp=(x+h)%j
            y=A*inv(x,j)%j
            yp=A*inv(xp,j)%j
            z=(y*inv(r,j)+j//2)%j-j//2
            zp=(yp*inv(r,j)+j//2)%j-j//2
            z2=(y*inv(rp,j)+j//2)%j-j//2
            z2p=(yp*inv(rp,j)+j//2)%j-j//2
            for s0,s1 in product((-1,1),repeat=2):
                assert (-s0*y*inv(r,j)+s0*z)%j==0
                assert (-s1*yp*inv(r,j)+s1*zp)%j==0
                assert (r*z*x-A)%j==(r*zp*xp-A)%j==0
                orientations+=1
            c=(r*z-rp*z2)//j
            cp=(r*zp-rp*z2p)//j
            assert r*z-j*c==rp*z2!=0
            assert r*zp-j*cp==rp*z2p!=0
            D=A*(z-zp)-r*h*z*zp
            assert D%j==0
            if D:
                nonzero+=1
            else:
                zero+=1
                if h:
                    assert (r*h*z+A)*(r*h*zp-A)==-A*A
                else:
                    assert z==zp
            locks+=1
    for A,r,h,z,zp in ((14,7,1,2,1),(14,7,-1,1,2),(14,7,-1,-2,-1)):
        assert A*(z-zp)-r*h*z*zp==0
        assert (r*h*z+A)*(r*h*zp-A)==-A*A
    print("finite orientations, locks, nonzero D, zero D:",
           orientations,locks,nonzero,zero)
if __name__=="__main__":
    corners()
    finite()
