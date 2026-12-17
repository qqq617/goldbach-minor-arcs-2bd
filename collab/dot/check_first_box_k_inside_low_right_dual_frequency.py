"""Finite audit of the low right dual-frequency subnorm."""
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product
from math import gcd

def ef(x,n): return exp(2j*pi*(x%n)/n)
def inv(x,n): return pow(x,-1,n)

crt=lift=zero_locks=0
for u,r,A,g,t,c in product([7,11],[17,19],[2,3],[1,2,-1],[3,5,23],[-3,-2,-1,1,2,3]):
    assert gcd(t,u)==1 and gcd(A*g,u*r)==1
    nu=(c*inv(u,r))%r
    bcap=[(-3,2),(-1,-1),(1,3),(2,2),(4,-1)]
    left=0j
    for b,w in bcap:
        for y in range(1,r):
            left+=w*ef(A*g*b*inv(r*t,u),u)*ef(-nu*y+A*g*b*inv(u*y,r),r)*ef(nu*t,r)
    right=0j
    for z in range(u*r):
        if (z-A*g*inv(t,u))%u or gcd(z,r)>1:continue
        y=(A*g*inv(z,r))%r
        Ag=A*g
        assert (z-A*g*inv(y,r))%r==0
        raw=sum(w*ef(b*z,u*r) for b,w in bcap)
        right+=raw*ef(c*(t-Ag*inv(z,u*r)),u*r)
        for zz in [z-u*r,z,z+u*r]:
            assert (t*zz-Ag)%u==0 and zz
            delta=((t-Ag*inv(zz,r))*inv(u,r))%r
            for jj in [delta-r,delta,delta+r]:
                D=(t*zz-Ag)//u-jj*zz
                assert D%r==0
                if D==0:
                    assert Ag%zz==0
                    zero_locks+=1
                lift+=1
    assert abs(left-right)<1e-8,(left,right)
    crt+=1

tags=0
for z,A,c in product(range(2,80),[12,27,40,47],range(1,24)):
    a=gcd(z,A)
    b=gcd(z//a,c)
    q=z//(a*b)
    assert a*b==gcd(z,A*c)
    assert gcd(A//a,q)==gcd(c//b,q)==1
    tags+=1

worst=[None]*5
C=Q('.0523')
d=Q('.014')
for z,s,q in product(map(Q,['.28995','.29005']),
                     map(Q,['.29989','.300185']),
                     map(Q,['.5624','.5625'])):
    f=z+s-q
    h=z+s+q-1
    vals=[f+2*h-2*s, f-2*d, f+2*h+2*C-2*s,
          5*C/2+(f-z)/2, f+h+2*C-z]
    worst=[v if w is None else max(v,w) for v,w in zip(vals,worst)]
assert worst==list(map(Q,['-.267165','-.000165','-.162565','-.0003575','-.004980']))
print(f'{crt} Fourier/CRT identities, {lift} physical c-dual locks, '
      f'{zero_locks} true zero divisors, {tags} joint projective gcd tags')
print('corner bounds:',*worst)
