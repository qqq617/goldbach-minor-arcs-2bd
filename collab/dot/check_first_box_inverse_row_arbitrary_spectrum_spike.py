#!/usr/bin/env python3
import cmath
from fractions import Fraction as F
from itertools import product
from random import Random
from math import pi

def e(m,t): return cmath.exp(2j*pi*(t%m)/m)
rng=Random(13402972)
checks=0
for u in (7,11,13,17,19,23,29):
    for beta in range(3*u,5*u):
        if beta%u==0: continue
        R=[0]+[F(rng.randrange(3),5) for _ in range(u-1)]
        rho=sum(R)/(u-1)
        f=[F(0)]+[R[v]-rho for v in range(1,u)]
        z=[complex(rng.randrange(-3,4),rng.randrange(-3,4))/7 for _ in range(u)]
        G=set(rng.sample(range(u),rng.randrange(1,u)))
        coeff=[sum(float(f[beta*v%u])*z[v].conjugate()*e(u,t*v) for v in range(1,u)) for t in range(u)]
        lhs=sum(coeff[t] for t in G)/u
        rhs=sum(float(f[beta*v%u])*z[v].conjugate()*sum(e(u,t*v) for t in G)/u for v in range(1,u))
        assert abs(lhs-rhs)<1e-10
        mass=sum(float(f[beta*v%u])**2*abs(z[v])**2 for v in range(1,u))
        assert abs(sum(abs(t)**2 for t in coeff)-u*mass)<1e-10
        assert abs(lhs)**2<=len(G)*mass/u+1e-10
        checks+=1
print("signed zero-spike / Parseval tests:",checks)
corners=list(product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))))
def vals(m):
    out=[]
    for z,s,q in corners:
        p=q-s
        h=z+s+q-1
        b=s+m/2+q-3*z/2-F(".5")
        out.append((b,b+2*h-s,z+3*s+2*h-(p+5*s+h)))
    return tuple(max(x[j] for x in out) for j in range(3))
a=vals(F(".1340"));b=vals(F(".1338"))
assert a[:2]==tuple(map(F,("-.00524","-.000105")))
assert b[:2]==tuple(map(F,("-.00534","-.000205")))
assert a[2]<0
assert b[0]+F(".005285")==F("-.000055")
print("exact corners .1340/.1338:",[float(x) for x in a],[float(x) for x in b])
