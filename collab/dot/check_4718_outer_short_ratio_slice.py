"""Finite checks of shifted buckets, low-degree masks, and exact margins."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

n=0
for p,u,v0,s in ((5,11,17,21),(7,13,23,55),(11,17,29,39)):
    c0=u*v0
    assert gcd(p*s,c0)==gcd(p,s)==1
    for a in range(-30,31):
        if a%p==0 or gcd(a,s)!=1: continue
        lam=a*pow(s,-1,p)%p
        b=(a-lam*s)//p
        assert a==p*b+lam*s and gcd(b,s)==1
        assert F(b,s)+F(lam,p)==F(a,p*s)
        for X in range(1,c0):
            if gcd(X,c0)!=1: continue
            assert (a*X*pow(p*s,-1,c0)
                    -lam*X*pow(p,-1,c0)-b*X*pow(s,-1,c0))%c0==0
            n+=1
print("shifted bucket exact common phase and reciprocal real offset",n)

rng=Random(4718257)
n=0
for p in (5,7,11,13):
    lambdas=range(1,p)
    S=[(a,b) for a,b in product(lambdas, repeat=2) if a!=b]
    def degree(E):
        return max((sum((i if k==0 else j if k==1 else (i-j)%p)==a for i,j in E)
                    for k,a in product(range(3),lambdas)),default=0)
    for t in range(20):
        if t<5:
            E=[[(a,(m*a)%p) for a in lambdas] for m in (2,p-1)]
        else:
            E=[[ab for ab in S if rng.randrange(5)==0] for _ in range(2)]
        ds=list(map(degree,E))
        X=[{a:rng.randint(0,7) for a in lambdas} for _ in range(4)]
        Eprod=[(a,b,c,d) for (a,b),(c,d) in product(*E)]
        D=[(a,b,c,d) for a,b,c,d in Eprod if (a-b-c+d)%p==0]
        assert all(sum(q[i]==a for q in D)<=ds[0]*ds[1] for i,a in product(range(4),lambdas))
        scale=ds[0]*ds[1]
        ho4=scale
        for f in X: ho4*=sum(v**4 for v in f.values())**.25
        def amp(q): return X[0][q[0]]*X[1][q[1]]*X[2][q[2]]*X[3][q[3]]
        diag=sum(map(amp,D))
        bg=sum(map(amp,Eprod))
        assert diag<=ho4+1e-7
        assert bg<= (p-1)*ho4+1e-7
        target=F(p*diag)-F(p,p-1)*bg
        # Compare with arithmetic signal, including both mean subtractions.
        def e(k,y): return exp(2j*pi*(k*y%p)/p)
        f={i:[e(i,y)+1/(p-1) for y in lambdas] for i in lambdas}
        aa=[sum(X[0][a]*X[1][b]*f[(a-b)%p][y] for a,b in E[0]) for y in range(p-1)]
        bb=[sum(X[2][a]*X[3][b]*f[(a-b)%p][y] for a,b in E[1]) for y in range(p-1)]
        assert abs(sum(x*y.conjugate() for x,y in zip(aa,bb))-float(target))<1e-7
        n+=1
print("true centered kernel / skew and dense graph bounds",n)

bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
rows=[]
for y,pi,eta,d,j in product(*[map(F,b) for b in bounds]):
    q=pi+eta; sig=q-d-j; rho=eta-j
    h=y+sig+q-1; m=2*h-sig
    rows.append((2*rho-h, 2*m-rho, 2*m+sig+h-2*y, 2*m+sig+h-2*y+F(".0008")))
peaks=list(map(max,zip(*rows)))
assert peaks==list(map(F,("-.048124","-.053873","-.001063","-.000263")))
print("Poisson lock and independent exact corners",peaks,list(map(float,peaks)))
