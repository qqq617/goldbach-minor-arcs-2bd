from fractions import Fraction as F
from itertools import product
from math import gcd

mapping=averages=ram=0
for Q,k in product((5,8,12,15,18,24,25,27,30,35,36,40,49,60,72,84,105,120),
                   (-12,-9,-5,-3,-1,1,2,4,6,9,12)):
    u=gcd(k,Q)
    Qp=Q//u
    bar=pow(k//u,-1,Qp) if Qp>1 else 0
    while gcd(bar,Q)>1:
        bar+=Qp
    for a in (-7,-3,1,4,9):
        reachable={(a+k*n)%Q:n for n in range(Qp)}
        assert len(reachable)==Qp and set(reachable)=={x for x in range(Q) if (x-a)%u==0}
        for x,n in reachable.items():
            assert (u*n-bar*(x-a))%Q==0
            mapping+=1
        if gcd(a,u)==1:
            abar=pow(a,-1,u) if u>1 else 0
            left={pow(x,-1,Q) for x in reachable if gcd(x,Q)==1}
            right={y for y in range(Q) if gcd(y,Q)==1 and (y-abar)%u==0}
            assert left==right
            ram+=1
    for D in range(1,Q+1):
        if Q%D:continue
        D0=gcd(D,Qp)
        for nu in (-9,-2,-1,0,1,4,11):
            assert sum((nu*bar+lam*Qp)%D==0 for lam in range(u))==(u*D0//D if nu%D0==0 else 0)
            averages+=1

num=0
for r,s,t1,t2,c,e,de,alpha in product((5,7),(11,13),(17,19),(23,29),(1,4,6),(1,2,3),(1,2,3),(1,5,7)):
    if gcd(alpha,c)>1:continue
    DD=de*e*c
    beta=pow(r*s,-1,DD) if DD>1 else 0
    ga=pow(alpha*t1*t2,-1,c) if c>1 else 0
    Lb=(1-beta*r*s)//DD
    Lg=(1-ga*alpha*t1*t2)//c
    for h,ell in product((-4,-1,1,3),(-t2,-1,1,t2)):
        th=2*h*3*Lb*t1*t2+ell*Lg*r*s
        assert gcd(th,s)==1 and (th%t2==0)==(ell%t2==0)
        num+=1

dyads=[]
for a,b,c,pi,et,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-et+s
    for G,loss in product((f-1000,f),(0,2000)):
        j=F(1_000_000-loss+G-s,2)
        dyads.append((j,s,G))
assert min(j for j,s,G in dyads)>=F(438768)
assert max(s+65700-j/2 for j,s,G in dyads)<-6000
assert max(6000+207300-j/2 for j,s,G in dyads)<-6000
assert max(G-j for j,s,G in dyads)<-400000
assert F(1492)-F(6000,2)==-1508
print(mapping,averages,ram,num,len(dyads))
