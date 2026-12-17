#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random
ME=10**6
P0=(146161,147033,147325,499179,60769,147650)
bK=F(49,375)    # .098*(4/3) = .130666...
bc=F(158000,ME)
corners=[(0,0),(0,F(54,100)),(bK,F(7,4)*bK),
         (bK,F(54,100)),(bc,F(297,1000)),(bc,F(54,100))]
ans=[[] for _ in range(5)]
for ds in product((-5,5),repeat=6):
    a,b,c,p,e,s=(F(x+y,ME) for x,y in zip(P0,ds))
    n=a+b+c;q=p+e;h=n+q+s-1;f=n-q+s;r=2*s-h
    for beta,x in corners:
        gamma=F(287000,ME)+beta
        alpha=max(F(2000,ME),F(1,10)-F(3,4)*beta)
        assert x>=max(F(7,4)*beta,F(5,2)*beta-F(98,1000))
        for j,z in enumerate((
            F(5,2)*gamma+6*s-r-1-(1+F(144000,ME)-f)/2+alpha-x,
            F(3,2)*gamma+3*s-r+f-1,   # 1/S endpoint or B-step +r'
            gamma+2*s+(1-q+s+F(1600,ME))-1-r/2-alpha-x,
            gamma+4*s-1-2*x,
            gamma/2+2*s+(1-q+s+F(1600,ME))-1-r-x, # j=0 short n
        )):
            ans[j].append(z)
ans=tuple(max(w) for w in ans)
nums=tuple(z*2*ME for z in ans)
assert nums==(-3235,-16934,-3929,-244760,-238112),nums

def inv(a,m):return pow(a,-1,m) if m>1 else 0
def merge(x,m,y,n):return (x+m*((y-x)*inv(m,n)%n))%(m*n)
rnd=Random(145)
nb=zero=0
for _ in range(150000):
    r,s,rp,t=rnd.sample((5,7,11,13,17,19,23),4)
    p=r*s;j=rnd.randrange(2);i=rnd.randrange(2)
    M=r*rp**j
    eps,th=rnd.choice((1,-1)),rnd.choice((1,-1))
    d3,d1,cA,qb,g,L,BS,nu,H=[rnd.randrange(1,50) for _ in range(9)]
    d1*=d3
    BS*=t**i
    if gcd(d1*cA*qb*g*L*BS*nu,p*rp**j)!=1 or gcd(H,p)!=1: continue
    if gcd(qb,BS)!=1:continue
    Ld=L*rp**j
    n=eps*th*d1*inv(d3,s)*nu*Ld*inv(H,s)%s+rnd.randrange(-7,8)*s
    if not n:continue
    C=g*th*cA*qb
    # Full r, r' additive B slope, separately before merging.
    mu_r=(-eps*th*d1*inv(d3,r)*nu*inv(s*H,r)+n*inv(s*Ld,r))*inv(C,r)*d3%r
    if j:
        coh=n*inv(r*s*L*C,rp)*d3%rp
        Mgam=(rp*mu_r+r*coh)%M
    else:
        Mgam=mu_r
    for k in (-2,0,3):
        J=qb*s*BS*Mgam-M*k
        f1=d3*BS*n-g*th*cA*L*J
        f2=H*f1-eps*th*d1*nu*BS*Ld
        assert f2%r==0 and f1!=0
        if j:assert f1%rp==0
        if f2==0:assert J%s==0
        nb+=1

# Genuine J=0 and F2=0 are possible at both j; include them explicitly.
for r,s,rp,j,nu,g,eps in product((5,7),(11,13),(17,19),(0,1),(1,31),(2,3),(-1,1)):
    L=1;BS=1;d3=1;d1=1;H=1;cA=1;th=1;qb=1
    n=eps*nu*L*rp**j
    M=r*rp**j
    u_r=(-eps*nu*inv(s,r)+n*inv(s*L*rp**j,r))*inv(g,r)%r
    u_p=n*inv(r*s*L*g,rp)%rp if j else 0
    assert (u_r*rp**j+j*r*u_p)%M==0
    J=0;f1=n;f2=H*f1-eps*nu*L*rp**j
    assert f2==0 and f1!=0 and (not j or n%rp==0)
    zero+=1
assert nb>=300,nb
print(nums, nb, zero)
