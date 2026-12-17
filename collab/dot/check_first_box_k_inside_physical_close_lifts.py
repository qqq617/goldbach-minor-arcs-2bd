"""Finite CRT and physical-lift audit for the k-inside Q comparison."""
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product
from math import gcd

def inv(a,n): return pow(a,-1,n)

def e(a,n): return exp(2j*pi*(a%n)/n)

identities=centers=recurrences=shared_aps=0
for u,l,d,dp in [(47,2,19,23),(19,2,11,23),(59,6,17,23),(53,3,23,29)]:
    g,gp=(u-d)//l,(u-dp)//l
    assert u-d==l*g and u-dp==l*gp
    for p,r,rp,A in product([25,33,37,49,55,64],[67,71,73],[67,71,73],[41,43,59,83]):
        if gcd(p,A*l*u*r*rp)>1 or gcd(A,d*dp*l)>1 or gcd(l,r*rp)>1:
            continue
        L=l*p
        i=inv(d*p,u*r)
        assert A*(1+l*g*p*i)%u==0
        m0=A*(1+l*g*p*i)//u
        assert (u*m0-A)%L==0 and (d*m0-A)%r==0
        a0=(u*m0-A)//L
        assert (a0+A*inv(L,u))%u==0
        theta=Q(A,u*l*p*r)+Q(A*g*i,u*r)
        assert theta==Q(m0,L*r)
        theta_split=Q(A,u*l*p*r)-Q(A*inv(l*p*r,u),u)+Q(A*g*inv(u*d*p,r),r)
        assert (theta_split-theta).denominator==1
        identities+=1
        rev=A*(1+l*gp*p*inv(dp*p,u*rp))//u
        assert (rev-m0)%L==0
        shared_aps+=1
        for h in [-8,-5,0,2,7]:
            mp=m0+L*h
            ap=a0+u*h
            assert (u*mp-A)//L==ap
            assert u*(dp*mp-A)==l*(dp*p*ap-A*gp)
            assert ((dp*mp-A)%rp==0)==((dp*p*ap-A*gp)%rp==0)
            if (dp*mp-A)%rp==0:
                assert h%rp==((A-dp*m0)*inv(dp*L,rp))%rp
            recurrences+=1
        # Finite Fourier model of the exact constant subtraction over a right period.
        x0=m0%L
        for k in [-6,-2,1,4]:
            assert abs(sum(e(k*(x0+L*j),L*r) for j in range(r)))<1e-9
            centers+=1

corners=[]
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    h=z+s+q-1
    f=z+s-q
    corners.append((h+Q('.1470')-s,-f,h-s,-s))
worst=tuple(max(row[j] for row in corners) for j in range(4))
assert worst[0]==Q('-.000450')
assert all(y<0 for y in worst)
print(f'{identities} exact physical phases, {shared_aps} common first classes, '
      f'{recurrences} shifted gate checks, {centers} centered whole-period modes')
print('corner bounds:', *worst)
