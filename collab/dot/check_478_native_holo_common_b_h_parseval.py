from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from collections import Counter
base=(146161,147033,147325,499179,60769,147650)
ES=[]
for e in product((-5,5),repeat=6):
    a,b,c,pi,eta,sig=[x+y for x,y in zip(base,e)]
    h0=a+b+c+pi+eta+sig-10**6
    R=2*sig-h0
    ES.append(4*sig+3*518000-2*10**6-R)
assert max(ES)==-2543, max(ES)

n=0
for r,s in ((3,5),(5,7),(7,11)):
    for U,qb,qs,g,e in product(range(8,19),(1,2,3,5),(r,s,r*s),(1,2),(-1,1)):
        for sg in (-1,1):
            for d,v in product(range((U+qb-1)//qb,(2*U)//qb+1),(-4,-3,-2,-1,1,2,3,4)):
                b=sg*qb*d
                if gcd(b,r*s)!=1 or gcd(v,qb*qs)!=1: continue
                M=abs(b)*r*s
                nu=d*(r*s//qs)*v
                assert M//gcd(nu,M)==qb*qs
                for h in range(-6,7):
                    if gcd(h,r*s)!=1: continue
                    lhs=F(-e*sg*nu*pow(h,-1,r*s),r*s)
                    rhs=F(-e*sg*d*v*pow(h,-1,qs),qs)
                    assert (lhs-rhs).denominator==1
                    n+=1

for d0,d1,T in ((1,70,20),(12,17,500),(48,60,96)):
    counter=Counter(d*v for d in range(d0,d1+1) for v in range(-T,T+1) if v)
    assert not counter[0]
    assert max(abs(u) for u in counter)<=d1*T
    for eta,m in counter.items():
        div=sum(1 for d in range(d0,d1+1) if eta%d==0 and abs(eta//d)<=T)
        assert m==div
print("exact phase, product fibers, twice-millionths:",n,max(ES))