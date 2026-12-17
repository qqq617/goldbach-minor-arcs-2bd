#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
ME=10**6
base=(146161,147033,147325,499179,60769,147650)
lo=F(228000,ME)
hi=F(240000,ME)
XX=F(0,ME)
Acut=F(500,ME)
rows=[[] for _ in range(8)]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,ME) for x,y in zip(base,ds))
    n=a+b+c; q=pi+eta; h=n+q+s-1; f=n-q+s; r=2*s-h
    vmax=4*s-h+F(3200,ME)
    kmin=2*s+F(24800,ME)
    kmax=2*s+f
    gmin=F(28000,ME)
    bmin=(1+F(144000,ME)-f)/2
    bmax=(1+vmax-kmin)/2
    z=(-F(1,2)+4*s-(r+gmin)/2+vmax/2-lo+Acut,
       hi+f-2*s,
       hi+kmax-4*s,
       vmax-lo-4*s,
       2*s-lo-kmin,
       s-lo+Acut,
       lo-bmin+F(329000,ME)+F(500,ME),
       bmax-hi-F(326800,ME)+F(500,ME))
    for j,u in enumerate(z):rows[j].append(u)
nums=tuple(max(v)*2*ME for v in rows)
print(nums)
assert nums==(-3250,-54098,-54098,-745774,-505600,-159690,-749,-6987),nums

# Independent compatibility rows for the same native arithmetic and error.
fixed=[[] for _ in range(9)]
omega=F(1,10**10)
theta=F(7,64)
deep=F(540000,ME)
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,ME) for x,y in zip(base,ds))
    h=a+b+c+pi+eta+s-1
    f=a+b+c-pi-eta+s
    R=2*s-h
    vmax=4*s-h+F(3200,ME)
    kmax=2*s+f
    kmin=2*s+F(24800,ME)
    bmax=(1+vmax-kmin)/2
    v=(-F(1,2)+theta+4*s+Acut-deep*(1-2*theta),
       bmax+2*s-1-lo+2*omega,
       vmax-lo-2*s,
       vmax+kmax-6*s,
       -(1+4*s-kmax-vmax)/2,
       (1+kmax+vmax)/2-s+deep,
       h-lo,
       R-s,
       -R)
    for j,u in enumerate(v):fixed[j].append(u)
out=tuple(max(z) for z in fixed)
print('compatibility', *(str(x) for x in out))
assert out[0] < -F(22,100)  # leakage, general Hecke
assert out[1] < -F(36,100)  # zero carrier relative scale
assert out[2] < -F(7,100)   # left height grows
assert out[3] < -F(10,100)  # right large-height overlap after true period
assert out[4] < -F(40,100)  # large-X w interval has >1 length
assert out[5] < F(13,10)    # C in finite c-cut, old 10 cutoff suffices
assert out[6] < -F(7,100)   # D0*R/S^2 lower margin for averaged h
assert out[7] <= -F(442,ME) # R/S
assert out[8] < -F(14,100)  # R^-1 saving for pinned artificial error
