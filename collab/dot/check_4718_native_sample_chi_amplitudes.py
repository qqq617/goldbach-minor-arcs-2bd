"""Verify native sample collisions, composite Gauss conductor factor, and exact endpoints."""
from collections import defaultdict
from cmath import exp, pi
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod, isqrt

def isp(n):
    return n>=2 and all(n%p for p in range(2,isqrt(n)+1))

checks=0
for u,r,G in product((89,97,101,103,107,109), (7*13,11*17,13*19), (1,2,3)):
    c=u*r
    A=2
    E=[]
    for l,g in product(range(2,22),range(G,2*G)):
        d=u-l*g
        if not isp(d) or d<=2*G or gcd(d*g,c)>1:
            continue
        X=A*g*pow(d,-1,c)%c
        assert X%u==-A*pow(l,-1,u)%u
        # For the native physical pair, A enters through X exactly once.
        s,t,a,b=23,29,2,3
        kappa=a*t-b*s
        assert (X*(a*pow(s,-1,c)-b*pow(t,-1,c))-kappa*A*g*pow(d*s*t,-1,c))%c==0
        E.append((g,d,l,X))
    assert len({e[-1] for e in E})==len(E)
    fibres=defaultdict(set)
    for a,b,a2,b2 in product(E,repeat=4):
        if a[-1]*b[-1]%c != a2[-1]*b2[-1]%c:
            continue
        G1,D1=a[0]*b[0],a[1]*b[1]
        G2,D2=a2[0]*b2[0],a2[1]*b2[1]
        assert (G1*D2-G2*D1)%c==0
        j=(G1*D2-G2*D1)//c
        assert gcd(G1,D1)==1
        assert G2%G1==(-c*j*pow(D1,-1,G1))%G1 if G1>1 else True
        assert D2==(G2*D1+c*j)//G1
        fibres[(a,b,j)].add(G2)
        checks+=1
    assert all(len(t)<=4 for t in fibres.values())
print("exact true sample-product collisions",checks)

def e(x,q):
    return exp(2j*pi*(x%q)/q)

def leg(x,p):
    y=pow(x%p,(p-1)//2,p)
    return -1 if y==p-1 else y

for primes in ((3,5,7),(5,7,11)):
    c=prod(primes)
    for modes in product((False,True),repeat=3):
        qs=[p for p,on in zip(primes,modes) if on]
        q=prod(qs)
        d=c//q
        def ch(x):
            return prod(leg(x,p) for p in qs)
        def ram(j):
            return sum(e(x*j,d) for x in range(d) if gcd(x,d)==1) if d>1 else 1
        tau=sum(ch(x)*e(x,q) for x in range(q)) if q>1 else 1
        assert abs(abs(tau)-q**.5)<1e-10
        for k in range(-3*c//4,3*c//4,3):
            lhs=sum(ch(x)*e(x*k,c) for x in range(c) if gcd(x,c)==1)
            rhs=tau*(ch(k*pow(d,-1,q)) if q>1 else 1)*ram(k)
            assert abs(lhs-rhs)<1e-8,(primes,modes,k,lhs,rhs)
print("Gauss primitive and partial-conductor factors, including nonunits")

vals=[]
for y,p,e,d,j in product(*[list(map(F,a.split())) for a in
     [".266975 .267177",".498325 .498527",".061649 .061851",
      ".211499 .215501","0 .001965"]]):
    q=p+e; ell=d+j; sig=q-ell; rho=e-j
    h=y+sig+q-1; f=y-ell; m=2*h-sig; eta=max(0,2*f+y-sig)
    vals.append((sig+h-2*y,m,eta,m/2+eta/2-F(".018"),
                 m/2+F(".018")-F(".022"),m/2-F(".004"),
                 m/2+(eta-F(".037"))/3))
z=list(map(max,zip(*vals)))
assert z==[F("-.008839"),F(".003989"),F(".030058"),F("-.0011785"),
           F("-.0020055"),F("-.0020055"),-F(109,240000)]
print("independent spectral-gate corners",list(map(float,z)))


