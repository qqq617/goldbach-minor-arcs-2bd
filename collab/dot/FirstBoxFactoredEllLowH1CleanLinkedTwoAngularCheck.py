#!/usr/bin/env python3
"""Full-line coherent T variable, mixed two-label divisor coverage and corners."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, prod, pi
from cmath import exp

counts=[0]*8
P=(13,17,19,23)
m=prod(P)

def crt(aa):
    return sum(a*(m//p)*pow(m//p,-1,p) for p,a in zip(P,aa))%m

def ds(d): return [a for a in range(1,d+1) if d%a==0]

# Both ordered families 3+1 and 2+2, arbitrary signs and zero labels.
for x,y,d,l,kap,u in product((-2,0,1),(2,3),(5,8,9,11,12,25),(-5,-1,1,3),
                              (-5,-1,0,2,10),(1,2,3,4)):
    if gcd(d,m*l*u)>1 or gcd(l,m)>1: continue
    for mult in (1,2,3):
        for first in combinations(range(4),mult):
            aa=tuple(x if i in first else y for i in range(4))
            A=crt(aa)
            for a in ds(d):
                t0=(x+y+u)%a
                assert ((t0*m)%a)*pow(m,-1,a)%a==t0 if a>1 else t0==0
                tau=(d//a)*t0
                Tp=(3*pow(u,-1,d))%d
                TB=Tp+tau
                n=l*(TB+d*A)-m*kap
                kap_res=(kap-l*tau*pow(m,-1,d))%d
                assert (n*pow(m,-1,d)*u-3*l*pow(m,-1,d)+kap_res*u)%d==0
                for d0 in ds(gcd(kap_res,d)):
                    sb=d*l*A+l*tau-m*kap
                    assert sb%d0==0
                    ss=sb//d0
                    assert n==d0*ss+l*Tp
                    for p,a_i in zip(P,aa):
                        card=d*l*a_i+l*tau-d0*ss
                        assert card%p==0 and card!=0
                        counts[0 if mult in (1,3) else 1]+=1
                    assert (d*l*A+l*tau-d0*ss)//m==kap
                if n<0: counts[2]+=1

# Cyclic finite Fourier endpoint variation, with nonperiodic arch sample.
for d in (8,11,17,28,43):
    J=100
    ar=[F(1)+F(i*i,J*d*d) for i in range(d)]
    var=sum(abs(ar[i]-ar[i-1]) for i in range(d))
    assert var<=F(2,J)
    for j in range(1,d):
        js=min(j,d-j)
        coeff=sum(float(ar[t])*exp(-2j*pi*j*t/d) for t in range(d))/d
        assert abs(coeff)<=float(var)/(4*js)+1e-12
        counts[3]+=1

for dk,nu,d in product(range(-7,8),range(1,10),range(2,40)):
    f=gcd(dk,nu,d)
    g=gcd(dk,d)
    for j in (-9,-2,-1,1,3,8):
        assert gcd(dk,j*nu,d)==f*gcd(g//f,j)
        counts[4]+=1

base=[]
loss=[]
for z,s,q,B in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('.2899','.2903'))]):
    k=z+q+s-1
    base.append(s/2+k/2-B)
    loss.append(z/2-s+k)
    counts[5]+=1
    assert base[-1]+F('.0390')+max(0,loss[-1]+F('.0390'))/2<=F('-.0061525')
    counts[6]+=1
    assert 3*s-B-F('.0230')>F('.58')  # X_n/d is comparable to S U/h
    counts[7]+=1
assert max(base)==F('-.06344') and max(loss)==F('-.002425')
assert all(counts)
print("three-plus-one, two-plus-two, signed and periodic counts",counts)
print("limiting relative linear bound",-0.0061525)
