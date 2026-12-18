from collections import Counter
from itertools import product
from random import Random
from math import gcd

rng=Random(743239)
cases=zero_lin=corrections=signed=0
for _ in range(1600):
    r,s,t2=rng.sample((17,19,23,29,31),3)
    J=rng.choice([-1,1])*rng.randint(1,75)
    k=rng.choice([-1,1])*rng.randint(1,11)
    if gcd(J,r*k)>1:
        continue
    mod=s*abs(J)
    if gcd(k*r,mod)!=1:
        continue
    invk=pow(k,-1,mod)
    h=rng.choice([-1,1])*rng.randint(1,min(r,s)-1)
    A=rng.randint(1,500)
    if gcd(r*s*t2,A)>1:
        continue
    a=(-(1 if J>0 else -1)*h*k*A*pow(r,-1,mod))%mod
    assert gcd(a,mod)==gcd(abs(J),h*A)
    for n in (0,1,-2,19):
        l=Counter((n*i+a*pow(J+k*i,-1,mod))%mod for i in range(mod) if gcd(J+k*i,mod)==1)
        u=Counter((-n*invk*J+n*invk*x+a*pow(x,-1,mod))%mod for x in range(mod) if gcd(x,mod)==1)
        assert l==u
        cases+=1
        zero_lin+=n==0
    for B in (1,21,61):
        ex=[i for i in range(-B,B+1) if gcd(J+k*i,mod)==1 and (J+k*i)%t2==0]
        if mod%t2==0:
            assert not ex
        else:
            assert all((i+J*pow(k,-1,t2))%t2==0 for i in ex)
            assert len(ex)<=1+2*B//t2
        corrections+=bool(ex)
    signed+=J<0 and k<0

ma=[-10**9]*3
for a,b,c,pi,eta,s in product(*[(n-5,n+5) for n in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s
    for g,B in product((f-1000,f),(0,2000)):
        omega2=1000000-B+g+s
        vals=(8*1492+4*(s+g)-omega2, 8*1492-4*s, 4*s+2*g-omega2)
        ma=[max(u,v) for u,v in zip(ma,vals)]
assert ma==[-458346,-578644,-526784]
assert cases>2000 and zero_lin>500 and corrections>200 and signed>100
print("signed AP",cases,"zero linear",zero_lin,"actual missing line",corrections,"signed J,k",signed)
print("native maxima",ma[:2],"denominator",8000000,"S / B aperture",ma[2],"/2000000")
