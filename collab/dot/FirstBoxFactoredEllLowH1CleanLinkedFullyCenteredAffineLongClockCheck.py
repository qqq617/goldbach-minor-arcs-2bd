#!/usr/bin/env python3
"""Exact clock/CRT/partial-inverse checks; taper model only is piecewise linear."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def antitriangle(x):
    if x<=-1:return F(0)
    if x<=0:return (x+1)**2/2
    if x<=1:return F(1,2)+x-x*x/2
    return F(1)
def omega(L,x):
    return (antitriangle(x+L/2)-antitriangle(x-L/2))/L

def main():
    n_per=n_crt=n_lock=n_rep=0
    for L0,z0 in product(range(1,11),range(-40,41)):
        L,z=F(L0,2),F(z0,13)
        assert sum(omega(L,z+j) for j in range(-13,14))==1
        assert omega(L,z)>=0
        n_per+=1
    for B,d in product(list(range(-11,0))+list(range(1,12)),(5,7,11,13)):
        for w0 in range(d):
            for t0 in range(abs(B)):
                assert sum(omega(F(13,3),F(t0+abs(B)*j,B)+F(w0,d*B))
                           for j in range(-6,7))==1
                n_rep+=1
    M=5*7*11*13
    for d in (3,17,19):
        for c in range(-28,29):
            for w0 in range(d):
                z=F(c*w0*pow(d,-1,M),M)-F(c*w0,d*M)+F(c*w0*pow(M,-1,d),d)
                assert z.denominator==1
                n_crt+=1
            if not gcd(c,M)==1:continue
            for eta,N in product((1,d),range(-13,14)):
                if gcd(M,N)!=1:continue
                b0=(-N*pow(eta*c,-1,M))%M
                for i in range(-2,3):
                    B=eta*(b0+i*M)
                    assert (c*B+N)%M==0
                    n=(c*B+N)//M
                    assert (n==0)==(c*B==-N)
                    if n==0:assert gcd(B,M)==1
                    n_lock+=1
    print('checks',n_per,n_rep,n_crt,n_lock)
if __name__=='__main__': main()
