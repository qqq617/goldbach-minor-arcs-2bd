#!/usr/bin/env python3
"""Fourier Gram normalization, exact centre, and exponent budgets."""
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd,sqrt
from random import Random

def e(n,t): return cmath.exp(2j*cmath.pi*((t%n)/n))
rng=Random(1342)
trials=0
for u,be in product((7,11,13,19,23,29,31),(5,8,9,10,14,21)):
    if gcd(u,be)>1: continue
    v0=pow(be,-1,u)
    for _ in range(5):
        a=rng.randrange(1,u)
        gg=rng.sample(range(u),rng.randrange(1,u))
        ell={l:F(rng.randrange(1,6),7) for l in rng.sample(range(1,u),min(u-1,4))}
        R=[sum(w for l,w in ell.items() if (l*v-a)%u==0) for v in range(u)]
        rh=sum(R)/F(u-1)
        c={t:complex(rng.randrange(-9,10),rng.randrange(-9,10))/5 for t in gg}
        z=[sum(c[t]*e(u,v*v0*t) for t in gg)/sqrt(u) for v in range(u)]
        z0=[sum(e(u,v*v0*t) for t in gg)/u for v in range(u)]
        G=lambda t,s:sum(float(R[v])*e(u,v*v0*(t-s)) for v in range(u))/u
        q=sum(c[t]*c[s].conjugate()*G(t,s) for t,s in product(gg,gg))
        assert abs(q-sum(R[v]*abs(z[v])**2 for v in range(u)))<1e-9
        assert abs(sum(abs(x)**2 for x in z0)-len(gg)/u)<1e-9
        assert sum(R[v]-(rh if v else 0) for v in range(u))==0
        L=sum(abs(x)**2 for x in c.values())
        off=max((abs(G(t,s)) for t,s in product(gg,gg) if t!=s),default=0)
        assert q.real <= (float(sum(R))/u+len(gg)*off)*L+1e-9
        trials+=1
print("normalized Gram and axes checks:",trials)
corners=list(product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))))
m0,m,mb=map(F,(".124",".1342",".115"))
out=[]
for z,s,q in corners:
    h=z+s+q-1
    r=q-z-s
    out.append((m0+s-3*z/2,2*h-s+(m0+s-3*z/2)/2,r,
                m-z/2,2*h-s+(m-z/2)/2,
                r+m+s-2*z,2*m+s-5*z/2,
                r+m+mb+2*h-2*z,2*m+mb+2*h-5*z/2))
best=tuple(max(row[i] for row in out) for i in range(len(out[0])))
assert best==tuple(map(F,("-.01074","-.00016","-.02734","-.010775","-.0001275","-.17315","-.15629","-.053065","-.036205")))
assert best[0]/2+F(".005285")==F("-.000085")
print("exact endpoint maxima:",[float(x) for x in best])
