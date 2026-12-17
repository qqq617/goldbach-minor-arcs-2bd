#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
N=10**6
lo=F(180000,N); hi=F(226200,N)
base=(146161,147033,147325,499179,60769,147650)
out=[]
for diff in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,N) for x,y in zip(base,diff))
    n=a+b+c; q=pi+eta; h=n+q+s-1; f=n-q+s
    R=2*s-h
    ymax=4*s-h+F(3200,N)
    kmax=2*s+f; kmin=2*s+F(24800,N)
    Bmax=(1+ymax-kmin)/2
    eq=-F(1,2)+4*s-R/2-f/2
    assert eq==3*s+q-1
    out.append((eq-F(3000,N),ymax+kmax-lo-4*s,h-lo,
        hi+f-2*s,ymax-lo-4*s,2*s-lo-kmin,
        ymax-lo-2*s,Bmax+2*s-1-lo+F(2,10**10),
        -F(1,2)+F(7,64)+4*s-F(54,100)*F(25,32)))
u=tuple(max(z[j] for z in out) for j in range(len(out[0])))
print(*u,sep='\n')
assert u[0]==-F(77,N)
assert u[1]<-F(13,10000)
assert u[2]<-F(31,1000)
assert u[3]<-F(4,100)
assert u[4]<0 and u[5]<0
assert u[6]<-F(29,1000)
assert u[7]<-F(32,100)
assert u[8]<-F(22,100)
