#!/usr/bin/env python3
"""Exact counting/corner audit for the all-holomorphic #478 absorption."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, factorial

tests=0
for p,U in product((6,10,15,21,35,55,77,143),range(1,72)):
    E=isqrt(p*(2*U-1))
    a=sum((Q(e,p*t) for t in range(U,2*U) for e in range(1,E+1) if p*t%(e*e)==0),Q(0))
    b=2*sum((Q(gcd(p,e*e),p*e) for e in range(1,E+1)),Q(0))
    assert a<=b
    D=[g for g in range(1,p+1) if p%g==0]
    for e in range(1,E+1):
        assert gcd(p,e*e)==gcd(p,e)  # squarefree true p
    assert b<=2*len(D)*sum((Q(1,p*h) for h in range(1,E+1)),Q(0))
    tests+=1

# Elementary rational tiny-Z weight-coupling majorant, independent of J0:
# |J_j(x)| <= (x/2)^j * exp(x^2/4)/j! for x<=1; exp(x^2/4)<2.
bessel=0
for j0 in (1,3,9,23,65):
    for j1 in range(1,j0+1,2):
        for z in (Q(1,16),Q(1,32),Q(1,64),Q(1,1024)):
            s=sum((8*j*z**(j+j1)/factorial(j)/factorial(j1)
                   for j in range(1,j0+1,2)),Q(0))
            assert s<=16*z*z
            bessel+=1

B=[146161,147033,147325,499179,60769,147650]
den=10**6;t=Q(7,64); cap=Q(4200,den); Z=Q(8000,den)
M={}
def keep(k,v):M[k]=max(M.get(k,Q(-100)),v)
for eps in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[Q(x+u,den) for x,u in zip(B,eps)]
    n=a+b+c;q=pi+e;f=n-q+s;h=n+q+s-1;r=2*s-h
    assert 1+f+h-2*n-2*s==0
    for g in (Q(0),f):
        for d in (Q(0),cap):
            E=h+2*s-n-g/2+(g-f)/2+Q(3,2)*d
            keep('Regular',E+max(0,d+r-s+t*Z))
            keep('Pole',E)
            keep('Moving',E-s/2+g/2)
            keep('Switched L0/U',g+r-2*s+2*t*Z)
            keep('Old-cont Y/(pU)',r-2*s)
assert M['Regular']*64*den==-16928
assert M['Pole']*64*den==-312160
assert M['Moving']*64*den==-4134688
assert M['Switched L0/U']==Q(-118126,den)
assert M['Old-cont Y/(pU)']==Q(-148087,den)
print('exact:',tests,'original cont level densities;',bessel,'uniform tiny-Z couplings; 64 corners')
for k,x in M.items(): print(k,x,float(x))
