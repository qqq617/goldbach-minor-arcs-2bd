#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
P=10**6; z=F(0)
B=(146161,147033,147325,499179,60769,147650)
M=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(v+w,P) for v,w in zip(B,ds))
    h=a+b+c+pi+eta+s-1; R=2*s-h; f=a+b+c-pi-eta+s
    Ymax=4*s-h+F(3200,P); Ymin=2*s+F(144000,P)
    Km=2*s+f; K0=2*s+F(24800,P); d=F(118000,P)
    row=[]
    for b,gamma in ((0,F(1)),(1,F(3,2))):
        v=-F(1,2)+(4-gamma)*s-F(28000,2*P)+F(500,P)
        row.append(v+max(z,f,(3-b)*s-K0)/2+max(z,Ymax-3*s)/2)
        row.append(v+max(z,(3-b)*s-d-K0,b*s+Ymax+Km-d-4*s)/2+
                      max(z,Ymax-d-3*s)/2+max(-R,-d,2*(h-s)-d)/2)
    for b in (0,1,2):
        row.append(-F(1,2)+(4-b)*s-R-F(28000,2*P)+F(500,P)+
                   max(z,Ymax+Km-4*s+(b-2)*s)/2)
    v=F(347000,P)
    row.append(-F(1,2)+4*s-F(3,2)*R-F(28000,2*P)+F(500,P)+
               max(z,v+2*s-Ymin)/2+max(z,v+Km-4*s)/2)
    row.append((F(226200,P)+f-s)/2)
    M.append(row)
out=tuple(max(v[j] for v in M) for j in range(9));print(out)
assert out[:8]==tuple(F(n,2*P) for n in (-15457,-197492,-257746,-197492,-140086,-404457,-552112,-4328))
assert out[8] < F(54,1000)
# Verify both conditions v(0)=0 and sum(v)=0 are preserved by unitary
# finite Fourier, and the orthogonal projector formula commutes with it.
import cmath
for p in (3,5,7,11):
    def proj(a):
        av=sum(a[1:])/(p-1)
        return [0]+[x-av for x in a[1:]]
    def DFT(a):
        return [sum(c*cmath.exp(2j*cmath.pi*i*j/p) for i,c in enumerate(a))
                for j in range(p)]
    for j in range(p):
        x=[int(i==j) for i in range(p)]
        assert max(abs(a-b) for a,b in zip(DFT(proj(x)),proj(DFT(x))))<1e-12
print('unit-centered Fourier commutation checked')
