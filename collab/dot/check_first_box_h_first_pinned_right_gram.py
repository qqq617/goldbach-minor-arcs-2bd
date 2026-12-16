from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

def k2(p,a):
    return Counter((v+a*pow(v,-1,p))%p for v in range(1,p))

def reduce(C,p):
    return tuple(C[i]-C[p-1] for i in range(p-1))

def prod(C,D,p):
    out=Counter()
    for x,a in C.items():
        for y,b in D.items(): out[(x-y)%p]+=a*b
    return out

def shift(C,k,p):
    return Counter({(j+k)%p:v for j,v in C.items()})

n=0
for p in [3,5,7,11]:
 for alpha,beta,ome in product(range(1,p),range(1,p),range(p)):
    C=Counter()
    for m in range(p):
        C.update(shift(prod(k2(p,alpha*m),k2(p,beta*m),p),ome*m,p))
    if ome:
        B=shift(k2(p,alpha*beta*pow(ome,-2,p)),(-alpha-beta)*pow(ome,-1,p),p)
        B[0]-=1
        B=Counter({j:v*p for j,v in B.items()})
    else:
        B=Counter({0:p*p*(alpha==beta)-p})
    assert reduce(C,p)==reduce(B,p),(p,alpha,beta,ome)
    for b in range(1,p):
        K=k2(p,alpha*b)
        K=Counter({j:v*(p-1) for j,v in K.items()});K[0]-=1
        if b==1: U=Counter()
        U.update(shift(K,ome*b,p))
    right=Counter({(-alpha*pow(ome,-1,p))%p:p*(p-1)}) if ome else Counter()
    if ome: right[0]+=p
    assert reduce(U,p)==reduce(right,p)
    C=Counter()
    for m in range(1,p):
        J=Counter({j:v*(p-1) for j,v in k2(p,alpha*m).items()});J[0]-=1
        K=Counter({j:v*(p-1) for j,v in k2(p,beta*m).items()});K[0]-=1
        C.update(prod(J,K,p))
    assert reduce(C,p)==reduce(Counter({0:(p-1)**2*(p*p*(alpha==beta)-p-1)-(p-1)}),p)
    n+=1
print('Prime exact identities (three per case):',n)

n=0
for d,s,t in [(29,41,43),(47,67,71)]:
    P=d*s*t
    z=[(u,g) for g in range(1,7) for u in range(d//2,2*d)
       if (u-d)%g==0 and gcd(u,P)==1]
    for (u,g),(v,h) in product(z,repeat=2):
        D=u*h-v*g
        hits=sum(D%p==0 for p in (d,s,t))
        if hits>=2:
            assert (u,g)==(v,h) and Fraction(u,g)==Fraction(v,h)
        n+=1
print('Collision checks:',n)

exp=[(h*1.5+(sig-z)/2,h+(.303+z-sig)/2,h+z/2)
 for z,sig,q in product([.28995,.29005],[.29989,.300185],[.5624,.5625])
 for h in [z+sig+q-1]]
limits=[max(x) for x in zip(*exp)]
assert all(abs(x-y)<1e-12 for x,y in zip(limits,[.23417,.2991675,.29776]))
print('Corner exponents:', limits)
