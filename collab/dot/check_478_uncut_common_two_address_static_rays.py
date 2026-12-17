from math import gcd
from fractions import Fraction as F
from random import Random
from itertools import product

rng=Random(478536)
r,s=7,11
P=r*s
cases=odd=static=finite=zero_num=0
for _ in range(2200):
    h2,kap=rng.randrange(-30,31),rng.randrange(-30,31)
    if not h2 or not kap: continue
    k=rng.choice((-3,-2,-1,1,2,3))
    W,J=rng.randrange(-60,61),rng.randrange(-60,61)
    Wp,Jp=W+k*h2,J+k*kap
    Ab=h2*J-kap*W
    if not W*J*Wp*Jp or gcd(Ab*J*Jp,P)>1: continue
    delta,b=rng.randrange(1,r),rng.randrange(1,r)
    c=rng.randrange(-100,101)
    xr=(-b*W*pow(delta*J,-1,r))%r
    ys=(-b*Wp*pow(delta*Jp,-1,s))%s
    x=(xr+r*((ys-xr)*pow(r,-1,s)%s))%P
    assert J*Wp-Jp*W==k*Ab
    for h in (-6,-5,-4,-3,-2,-1,1,2,3,4,5,6):
        l=(h*(x-c)+P//2)%P-P//2
        m=gcd(h,l)
        a,v=h//m,l//m
        assert m>0 and gcd(a,v)==1 and gcd(m,P)==1 and -P/2<l<P/2
        z=c*a+v
        L1=delta*z*J+b*a*W
        L2=delta*z*Jp+b*a*Wp
        assert L1%r==L2%s==0
        assert J*L2-Jp*L1==b*a*k*Ab
        assert L1 and L2
        cases+=1
        odd+=int(l<0 and a<0)
        static+=int(l==0)
        zero_num+=int(z==0)
    Wmass=F(19)
    assert (Wmass/P-Wmass/(r*(s+1))-Wmass/(s*(r+1))+
            Wmass/((r+1)*(s+1)))==Wmass/(r*s*(r+1)*(s+1))
    finite+=1
assert cases>7000 and odd>1700 and static>50 and zero_num>0
budget=F(1492,10**6)-F(5000,2*10**6)
assert budget==F(-1008,10**6)
print(cases,odd,static,zero_num,finite,budget)
