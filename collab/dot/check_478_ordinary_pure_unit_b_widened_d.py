#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
N=10**6
lo=F(226200,N); cut=F(100,N)
w=F(1,10**10); theta=F(7,64)
base=(146161,147033,147325,499179,60769,147650)
rows=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(v+u,N) for v,u in zip(base,ds))
    n=a+b+c; q=pi+eta; h=n+q+s-1; f=n-q+s
    R=2*s-h
    vmax=4*s-h+F(3200,N)
    km=2*s+F(24800,N); kp=2*s+f
    Bm=(1+F(144000,N)-f)/2
    Bp=(1+vmax-km)/2
    rows.append((
        -F(1,2)+4*s-(R+F(28000,N))/2+vmax/2-lo+cut,
        -(2*s-f), h-lo, vmax-lo-2*s,
        Bp+2*s-1-lo+2*w,
        -F(1,2)+theta+4*s+cut-F(540000,N)*(1-2*theta),
        lo-Bm+F(330800,N)+F(500,N),
        vmax-lo-4*s, 2*s-lo-km, vmax+kp-6*s,
        -cut+F(101,10**7), -R))
maxs=tuple(max(z[j] for z in rows) for j in range(len(rows[0])))
print(*maxs,sep='\n')
assert maxs[0] == -F(225,N)
assert maxs[1] == -F(267049,N)
assert maxs[2] == -F(78053,N)
assert maxs[3] == -F(75787,N)
assert maxs[4] < -F(368,N//1000)
assert maxs[5] < -F(221,1000)
assert maxs[6] == -F(749,2*N)
assert maxs[7] < 0 and maxs[8] < 0 and maxs[9] < 0
assert maxs[10] == -F(899,10**7)
assert maxs[11] < -F(147,1000)
