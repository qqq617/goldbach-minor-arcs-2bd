from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,m):
    return pow(a,-1,m) if m>1 else 0

def ceil(x):
    return -((-x).__floor__())

r,s,t1,t2=3,5,7,11
S0=r*s
L=S0*t1*t2
products=high=low=gcds=0
for K,theta,n,A,Pmul,thetap in product((2,13,17),(19,23,31,47,53),
                                      (-3,-1,1,3),(-11,-5,-1,1,5,11),
                                      (1,23,150),(17,29,101,131)):
    if gcd(A,K)>1 or gcd(theta*thetap,L)>1 or gcd(K,L)>1:
        continue
    c=n*L
    D=K*theta; Dp=K*thetap
    x=F(A,D); d=-((c*x).__floor__())
    while gcd(c,d)>1:
        d+=1
    a=inv(d,abs(c)); b=(a*d-1)//c
    P0=abs(c)*Pmul
    y=F(1,P0)
    t=c*x+d
    zabs=t*t+(c*y)**2
    if not F(1,20)<=zabs<=20:
        continue
    yp=y/zabs
    xp=F(a,c)-t/(c*zabs)
    Ap=A+K*((xp*Dp-A)/K+F(1,2)).__floor__()
    Uwin=max(1,ceil(P0*abs(xp-F(Ap,Dp))))
    E1=c*A+d*D
    E2=a*Dp-c*Ap
    Delta=(a*A+b*D)*Dp-E1*Ap
    if not Delta:
        continue
    assert Delta%K==(-c*A*Ap)%K
    assert E1*E2-D*Dp==c*Delta
    if abs(c)*20*Uwin>=P0:
        assert abs(Delta)*P0<=1000*Uwin**3*D*Dp
        high+=1
    else:
        assert abs(Delta)*P0<=1000*Uwin*D*Dp
        low+=1
    g=gcd(A,D); gp=gcd(Ap,Dp)
    assert Delta%(g*gp)==0 and gcd(g*gp,K*S0)==1
    q=theta//g; qp=thetap//gp
    delta=Delta//(g*gp)
    A0=A//g; D1=E1//g
    As=(d*Ap-b*Dp)//gp
    Qs=(-c*Ap+a*Dp)//gp
    assert A0%K==A*inv(g,K)%K and gcd(K*q,S0)==1
    prod=D1*Qs
    assert prod-c*delta==K*K*q*qp and prod%S0!=0
    assert prod%(K*q)==c*delta%(K*q)
    assert prod%S0==K*K*q*qp%S0
    assert D1%(K*q)==c*A0%(K*q)
    assert (D1-c*A0)//(K*q)==d
    assert (prod-c*delta)//(K*K*q)==qp
    assert (A0*Qs-delta)//(K*q)==As
    assert gp*(a*As+b*Qs)==Ap and gp*(c*As+d*Qs)==Dp
    products+=1

# Stable low-c examples with both exact elevations and nonzero determinants.
for theta in range(900,1100):
    thetap=theta+(L//2)
    if gcd(theta*thetap,L)>1:
        continue
    K=2; a=d=A=Ap=1; b=0; c=L; D=K*theta; Dp=K*thetap
    P0=100*c; x=F(A,D); y=F(1,P0); t=c*x+d
    yp=y/(t*t+(c*y)**2)
    xp=F(a,c)-t/(c*(t*t+(c*y)**2))
    Uwin=max(1,ceil(P0*abs(xp-F(Ap,Dp))))
    assert F(1,4)<=yp/y<=1 and c*20*Uwin<P0
    Delta=(a*A+b*D)*Dp-(c*A+d*D)*Ap
    assert Delta==-1 and abs(Delta)*P0<=1000*Uwin*D*Dp
    low+=1
for q,c,K,b0 in product((5,9,12,15,20,27,36,45,50),
                         (-21,-8,-4,1,4,9,11,21),(2,7,9),(-11,1,2,9)):
    for z in set(c*(b0+K*t)%(K*q) for t in range(q)):
        assert sum(c*(b0+K*t)%(K*q)==z for t in range(q))==gcd(c,q)
        gcds+=1

mx_aligned=-10**9; mx_translation=-10**9; mx_nonaligned=-10**9
winners={}
T=443100
for h in (0,24000):
    dmax=48500-2*h
    assert dmax>=0
    Mh=-10**9
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        assert 0<=h<2*s<T
        for g in (f-1000,f):
            for z in (0,g):
                for zu in (0,z):
                    zw=z-zu
                    for v,x,ch in product((0,g+2*s),(0,h,T),(0,2000)):
                        beta=v-g-2*s
                        ct=min(x,h+max(0,x-2*s))
                        base=(381952+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                                 +32*max(0,1000000-ch+T-x-8*s-z)
                                 +14*max(0,1000000-ch-beta-x-5*s-z))
                        al2=max(0,2*(v+h-4*s-zu)+x-z-g,
                                  2*(v+h+x-6*s-g-zu))
                        non=max(0,v+h-4*s-z-zu,v+h+x+g-6*s-2*z-zu,
                                  h+g+x-4*s-2*z-zu,h+2*g+2*x-6*s-3*z-zu)
                        mx_translation=max(mx_translation,base)
                        mx_aligned=max(mx_aligned,base+32*al2)
                        Mh=max(Mh,base+64*non+64*dmax)
    winners[h]=Mh
    mx_nonaligned=max(mx_nonaligned,Mh)
assert winners=={0:-43840,24000:-43840}
assert mx_nonaligned==-43840 and max(mx_translation,mx_aligned)<mx_nonaligned
assert products>1000 and high>1000 and gcds>1000
print(products,high,low,gcds,winners,mx_aligned,mx_translation)