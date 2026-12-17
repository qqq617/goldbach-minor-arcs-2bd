#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import gcd, pi
import cmath
from random import Random
rand=Random(17)

def inv(a,m):return pow(a,-1,m) if m>1 else 0
def e(z,m):return cmath.exp(2j*pi*((z%m)/m))
def crt(a,m,b,n):return (a+m*(b-a)*inv(m,n))%(m*n)
def near(a,b):assert abs(a-b)<1e-8*(1+abs(a)+abs(b)),(a,b)
checks=0
for r,s in ((5,7),(5,11),(7,13)):
    p=r*s
    rs=range(1,r);ss=range(1,s)
    W={(i,j):complex(rand.randrange(-10,11),rand.randrange(-10,11))
       for i,j in product(rs,ss)}
    def mean(i,j,mask):
        hr = rs if mask&1 else (i,)
        hs = ss if mask&2 else (j,)
        return sum(W[u,v] for u,v in product(hr,hs))/(len(hr)*len(hs))
    for nu in range(-p,p+1):
        for mask in range(4):
            c_r=1 if not(mask&1) else -F(1,r-1)
            c_s=1 if not(mask&2) else -F(1,s-1)
            ie=sum((-1)**(int(bool(j&1))+int(bool(j&2))) for j in range(4)
                if ((not(j&1) or nu%r==0) and (not(j&2) or nu%s==0)))
            assert ie==int(gcd(nu,p)==1)
            z=sum(mean(i,j,mask)*e(nu*inv(crt(i,r,j,s),p),p)
                  for i,j in product(rs,ss))
            zz=c_r*c_s*sum(W[i,j]*
                        (1 if mask&1 else e(nu*inv(s*i,r),r))*
                        (1 if mask&2 else e(nu*inv(r*j,s),s))
                        for i,j in product(rs,ss))
            near(ie*z,ie*zz)
            checks+=1
for _ in range(20000):
    r,s=7,11;p=r*s
    A2,g,d,d1,d3,cA,bq,B,h=[rand.randrange(1,25) for _ in range(9)]
    if gcd(A2*g*d*d1*d3*cA*bq*h,p)!=1 or gcd(B,bq)!=1:continue
    eps,th,rbit,sbit=rand.choice((-1,1)),rand.choice((-1,1)),rand.randrange(2),rand.randrange(2)
    mask=rbit+2*sbit
    yr=d3*B-g*th*cA*d*bq;ys=d3*B
    if gcd(yr,r)!=1 or gcd(ys,s)!=1:continue
    X=crt(B,bq,crt(yr*inv(d3,r),r,B,s),p)
    # local H masks, h inverse only on unremoved coordinates.
    Hlocal=crt(0 if rbit else inv(h,r),r,0 if sbit else inv(h,s),s)
    Z=(A2*inv(X,p*bq)+eps*th*d1*inv(d3,p)*d*bq*Hlocal)%(p*bq)
    Eb=rand.choice([v for v in range(1,bq+1) if bq%v==0])
    Q1=bq//Eb
    for er,es in product((0,1),repeat=2):
        QQ=Q1*(r if not er else 1)*(s if not es else 1)
        for w in (Z%QQ,Z%QQ-QQ,Z%QQ+1,0):
            qr=w*B-A2
            fr=w*yr-d3*A2 if rbit else (d3*h*w-eps*th*d1*d*bq)*yr-d3*d3*A2*h
            fs=w*ys-d3*A2 if sbit else (d3*h*w-eps*th*d1*d*bq)*ys-d3*d3*A2*h
            assert ((w-Z)%QQ==0)==(qr%Q1==0 and (er or fr%r==0) and (es or fs%s==0))
            if fr==0:assert yr and ((d3*A2 if rbit else d3*d3*A2*h)%yr==0)
            if fs==0:assert ys and ((d3*A2 if sbit else d3*d3*A2*h)%ys==0)
            checks+=1
M=10**6
base=(146161,147033,147325,499179,60769,147650)
bb=[]
for e0 in product((-5,5),repeat=6):
    a,b,c,pi0,eta,s=(F(x+y,M) for x,y in zip(base,e0))
    n=a+b+c;q=pi0+eta;hh=n+q+s-1
    u=4*s-hh+F(3200,M); bstar=(1+u-2*s-F(24800,M))/2
    bt=1-q+s+F(1600,M)
    bb.append((-s,bt-1-s,bstar+s-1))
nums=tuple(max(z[j] for z in bb)*2*M for j in range(3))
print(nums,checks)
assert checks>10000

assert nums==(-295290,-1116676,-579077), nums
