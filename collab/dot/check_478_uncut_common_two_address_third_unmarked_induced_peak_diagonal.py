from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,n):
    return pow(a,-1,n) if n>1 else 0

progress=aligned=heights=0
for theta0,K,n,Q in product((17,21,27,32,55,81,104,117),(2,3,5,6,7,13),
                            (-11,-4,-1,1,4,11),(1,7,11)):
    if gcd(Q,theta0)>1:
        continue
    den=theta0//gcd(n*K,theta0)
    for b in (-7,0,1,3,7,11):
        phase=Counter(n*Q*(b+K*q)%theta0 for q in range(theta0))
        assert len(phase)==den and set(phase.values())=={theta0//den}
        for z,w in ((0,F(1,15)),(F(1,7),F(1,22)),(F(5,6),F(1,18))):
            count=sum(occ for p,occ in phase.items() if z<=F(p,theta0)<=z+w)
            assert count<=theta0*(w+F(1,den))
        progress+=1

r,s,t1,t2=3,5,7,11
L=r*s*t1*t2
for K,theta,c0,x in product((2,13,17),(19,23,25,39,47,53),
                               (-3,-1,1,3),(-9,-3,-1,1,3,9)):
    if gcd(K,L)>1 or gcd(theta,L)>1 or gcd(x,K)>1:
        continue
    A=x
    D=K*theta
    c=K*L*c0
    d=-(F(c*A,D).__floor__())+1
    while gcd(c,d)>1:
        d+=1
    a=inv(d,abs(c))
    b=(a*d-1)//c
    E=c*A+d*D
    U=a*A+b*D
    g=gcd(A,D)
    assert g==gcd(U,E)==gcd(A,theta)
    if E==0:
        continue
    for gp0 in (1,3,4,5,13):
        gp=gp0*K//gcd(E//g,K)
        Ap=gp*(U//g)*(1 if E>0 else -1)
        Dp=gp*abs(E//g)
        assert Dp%K==0
        if gcd(Ap,K)>1:
            continue
        thetap=Dp//K
        if gcd(thetap,L)>1:
            continue
        assert U*Dp-E*Ap==0
        assert g*thetap==(1 if E>0 else -1)*gp*(c//K*A+d*theta)
        for kap in units(r*s):
            h=theta*inv(kap,r*s)%(r*s)
            hp=thetap*inv(kap,r*s)%(r*s)
            assert d%(r*s)==(1 if E>0 else -1)*g*inv(gp,r*s)*hp*inv(h,r*s)%(r*s)
            aligned+=1
        x0=F(A,D)
        xp=F(Ap,Dp)
        assert (c*x0+d)*(-c*xp+a)==1
        for yy in (F(1,abs(c)),F(2,abs(c)),F(1,2*abs(c))):
            yp=yy/((c*x0+d)**2+(c*yy)**2)
            # A dyadic elevated pair at this high-c scale has both
            # rational denominator factors bounded on exact alignment.
            xr=F(a,c)-(c*x0+d)/(c*((c*x0+d)**2+(c*yy)**2))
            assert (a-c*xp)-(c*x0+d)/((c*x0+d)**2+(c*yy)**2)==c*(xr-xp)
            if F(1,2)<=yp/yy<=2:
                w=abs((xr-xp)/yp)
                assert abs(-c*xp+a)<=abs(c*xr-a)+abs(c*yp)*w
                heights+=1

h=75000
T=443100
mx=-10**9
for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-p-e+s
    assert 0<h<2*s<T
    for g in (f-1000,f):
        for z in (0,g):
            for zu in (0,z):
                zw=z-zu
                for v,x,ch in product((0,g+2*s),(0,h,T),(0,2000)):
                    beta=v-g-2*s
                    ct=min(x,h+max(0,x-2*s))
                    two_prod=max(0,2*(v+h-4*s-zu)+x-z-g,2*(v+h+x-6*s-g-zu))
                    k=(381952+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                           +32*two_prod+32*max(0,1000000-ch+T-x-8*s-z)
                           +14*max(0,1000000-ch-beta-x-5*s-z))
                    mx=max(mx,k)
assert mx==-94464
assert progress>1000 and aligned>500 and heights>10
print(progress,aligned,heights,mx)
