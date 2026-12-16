#!/usr/bin/env python3
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def ds(n): return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    s,p=1,2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            s=-s
        p+=1
    return -s if n>1 else s
def e(n,t): return cmath.exp(2j*cmath.pi*(t%n)/n)
rng=Random(1102972)
checks=0
for u,beta in product((5,7,11),(4,6,8,9,10,15,18,21,25)):
    if gcd(u,beta)>1: continue
    c=u*beta
    for _ in range(20):
        q1,q2=rng.choice((13,17,19)),rng.choice((13,17,19))
        a1,a2=rng.randrange(1,15),rng.randrange(1,15)
        l1,l2=a1*pow(q1,-1,c)%c,a2*pow(q2,-1,c)%c
        A=rng.randrange(1,u)
        rs=[0]+[int(v==A or v==2*A%u) for v in range(1,u)]
        f=[F(0)]+[F(rs[v])-F(sum(rs),u-1) for v in range(1,u)]
        mu_mask=set(rng.sample(range(u),3));be_mask=set(rng.sample(range(beta),3))
        mult=[1,int(l1%u in mu_mask),int(l1%beta in be_mask),int(l1%u in mu_mask and l1%beta in be_mask)]
        for P in mult:
            a=P*sum(f[x%u]*e(c,x*(l1-l2)) for x in range(c) if gcd(x,c)==1)
            accum=0j
            for d in ds(beta):
                b=beta//d
                for x in range(u*d):
                    if x%u==0: continue
                    assert (b*x)%beta%b==0
                    assert (b*x)%u!=0
                    accum+=P*mu(b)*f[(b*x)%u]*e(c,b*x*(l1-l2))
            assert abs(a-accum)<1e-10
            checks+=1
    for x in range(c):
        if x%u==0: continue
        assert sum(x%(beta//d)==0 for d in ds(beta) if d<=7)<=len(ds(beta))
print("projector-preserving Ramanujan lift checks:",checks)
zc=list(product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))))
M=F(".011")
bounds=[]
for z,s,q in zc:
    h=z+s+q-1
    p=q-s
    bounds.append((M+p+s-2*z,M+p-z,2*M+q-3*z))
best=tuple(max(t[j] for t in bounds) for j in range(3))
assert best==tuple(map(F,("-.0064","-.01634","-.28535")))
opp=F("-.00538")
margins=((F("-.01198")+opp)/2,(best[1]+opp)/2,(best[0]+opp)/2,best[0])
assert margins==tuple(map(F,("-.00868","-.01086","-.00589","-.0064")))
print("small-d spectral intersection exponents:",[float(t) for t in margins])
