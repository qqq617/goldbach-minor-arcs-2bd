"""Finite checks for unit numerator projections; not a proof of #578."""
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

rng = Random(4718)
checks = 0
for u,p,q in [(17,7,11),(23,11,29),(13,5,19)]:
    r=p*q
    c=u*r
    for _ in range(800):
        l = rng.randrange(1,u)
        A = rng.randrange(1,u)
        Q = rng.randrange(2,c)
        if gcd(Q,c)!=1:
            continue
        kappa = rng.randrange(-2*c+1,2*c)
        if not kappa:
            continue
        xu = -A*pow(l,-1,u)%u
        for b,other in [(p,q),(q,p)]:
            c0=c//b
            x0s=[xu+k*u for k in range(other)]
            for x0 in rng.sample(x0s,3):
                xs=[x0+j*c0 for j in range(b)]
                rs=[x*kappa*pow(Q,-1,c)%c for x in xs]
                if kappa%b==0:
                    expected=b*(x0*(kappa//b)*pow(Q,-1,c0)%c0)
                    assert rs==[expected]*b
                else:
                    assert len(set(rs))==b
                    assert len({a%c0 for a in rs})==1
                if x0%other==0:
                    ys=[x//other for x in xs]
                    assert all(x%other==0 for x in xs)
                    assert {y%u for y in ys}=={(-A*pow(other*l,-1,u))%u}
                    assert {y%b for y in ys}==set(range(b))
                    assert all(z==other*(y*kappa*pow(Q,-1,u*b)%(u*b))
                               for z,y in zip(rs,ys))
                checks+=1
        for d in (u,u*p,u*q):
            if kappa%d==0:
                x=xu+u*rng.randrange(r)
                m=c//d
                assert x*kappa*pow(Q,-1,c)%c==d*(x*(kappa//d)*pow(Q,-1,m)%m)
                checks+=1
        coeff = (1-int(kappa%p==0))*(1-int(kappa%q==0))*(1-int(kappa%u==0))
        ie = sum((-1)**n for n,S in [(0,1),(1,u),(1,p),(1,q),(2,u*p),(2,u*q),
                                     (2,p*q),(3,c)] if kappa%S==0)
        assert coeff==ie==int(gcd(kappa,c)==1)
        checks+=1

hull=[
 ("0.266975","0.267177"),("0.498325","0.498527"),
 ("0.061649","0.061851"),("0.211499","0.215501"),("0","0.001965")
]
limits=[]
for y,pi,eta,d,j in product(*[[Fraction(x) for x in pair] for pair in hull]):
    ell=d+j
    v=pi-d
    rho=eta-j
    s=v+rho
    f=y-ell
    h=y+s+pi+eta-1
    limits.append({
        "rp, main":2*h-s-rho, "rV, main":2*h-s-v, "r volume":3*h-2*y,
        "u main": 2*h-f-y-s,"u volume":3*h-f-2*y,
        "triple impossible": h-y
    })
for key in limits[0]:
    n=max(row[key] for row in limits)
    assert n<0
    print(key,n,f"{float(n):.7f}")
print("projection/CRT cases",checks)
