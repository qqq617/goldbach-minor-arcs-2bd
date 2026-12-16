#!/usr/bin/env python3
"""Finite u-slice projection and CRT/Parseval checks with composite beta."""
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def fft_phase(n,t): return cmath.exp(2j*cmath.pi*(t%n)/n)
def ecsize(m):
    x=m
    p=2
    while p*p<=m:
        if m%p==0:
            x=x*(p+1)//p
            while m%p==0: m//=p
        p+=1
    if m>1: x=x*(m+1)//m
    return x
def factors(n):
    p=2
    while p<=n:
        if n%p==0:
            a=1
            while n%p==0: a*=p;n//=p
            yield p,a
        p+=1

rng=Random(81316)
checks=0
for u,b in product((5,7,11),(3,4,8,9,10,12,18,25)):
    if gcd(u,b)>1: continue
    bu,ub=pow(b,-1,u),pow(u,-1,b)
    for _ in range(4):
        r=[0]*u
        for v in rng.sample(range(1,u),min(u-1,4)): r[v]=rng.randrange(1,6)/7
        mass=sum(r)
        rho=mass/(u-1)
        f=[r[v]-(rho if v else 0) for v in range(u)]
        ys=[y for y in range(b) if gcd(y,b)==1]
        z={(v,y):complex(rng.randrange(-8,9),rng.randrange(-8,9))/5 for v,y in product(range(1,u),ys)}
        J=[[sum(f[v]*z[v,y].conjugate()*fft_phase(u,v*bu*t)*fft_phase(b,y*ub*g) for v,y in z)/b
              for g in range(b)] for t in range(u)]
        wr=sum(r[v]*abs(z[v,y])**2 for v,y in z)
        w0=sum(abs(z[v,y])**2 for v,y in z)
        om=set(rng.sample(range(u),rng.randrange(1,u)))
        m=len(om)
        n=(u+1)*ecsize(b)
        L=[[J[t][g] if t in om else 0j for g in range(b)] for t in range(u)]+[[0j]*b]
        mean=[sum(L[t][g] for t in range(u+1))/(u+1) for g in range(b)]
        diff=[[L[t][g]-mean[g] for g in range(b)] for t in range(u+1)]
        keep=[[J[t][g] if t in om else -sum(L[s][g] for s in om)/(u-m) for g in range(b)]
              for t in range(u)]+[[0j]*b]
        E=lambda arr:sum(abs(x)**2 for row in arr for x in row)/n
        for g in range(b):
            assert abs(sum(J[t][g] for t in range(u)))<1e-10
            assert abs(sum(diff[t][g] for t in range(u+1)))<1e-10
            assert abs(sum(keep[t][g] for t in range(u+1)))<1e-10
            assert all(abs(J[t][g]-keep[t][g])<1e-10 for t in om)
        for row in [*J,*diff,*keep,mean]:
            for p,pp in factors(b):
                for g in range(b):
                    assert abs(sum(row[(g+j*b//p)%b] for j in range(p)))<1e-10
        assert b*b*E(L) <= 2*m*(mass/u*wr+rho*rho*w0)+1e-10
        assert E(diff)<=E(L)+1e-10
        assert E(keep)<=u/(u-m)*E(L)+1e-10
        assert sum(abs(x)**2 for x in mean)/ecsize(b) <= m/(u+1)*E(L)+1e-10
        checks+=1
print("u-slice CRT, finite/local-primitive and energy trials:",checks)
corners=list(product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))))
a=[]
M=F(".016")
for z,s,q in corners:
    h=z+s+q-1
    rho=q-z-s
    a.append(((M+rho)/2, (M+rho)/2+2*h-s,(M+s+h-2*z)/2,rho+(s-z)/2))
best=tuple(max(x[i] for x in a) for i in range(4))
assert best==(F("-.00567"),F("-.0005825"),F("-.05554"),F("-.02237"))
print("exact endpoint gains:",[float(x) for x in best])
