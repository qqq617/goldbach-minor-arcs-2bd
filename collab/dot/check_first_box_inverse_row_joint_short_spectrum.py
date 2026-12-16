#!/usr/bin/env python3
"""Joint u/β masks, zero rows, reduced-modulus stripe, exact corner budget."""
import cmath
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def e(n,t): return cmath.exp(2j*cmath.pi*(t%n)/n)
def proj(z, n, om, a):
    return [sum(sum(z[w]*e(n,-a*w*t) for w in range(n))*e(n,a*v*t) for t in om)/n for v in range(n)]
def l2(z): return sum(abs(t)**2 for t in z)
rng=Random(49126)
tot=0
for u,b in product((5,7,11),(4,6,8,9,12,18,25)):
    if gcd(u,b)>1: continue
    inv_b,inv_u=pow(b,-1,u),pow(u,-1,b)
    for _ in range(5):
        vcap=set(rng.sample(range(u),rng.randrange(1,u)))
        ycap=set(rng.sample(range(b),rng.randrange(1,b)))
        ybad=[y for y in range(b) if gcd(y,b)>2]
        def du(z): return [[proj([z[v][y] for v in range(u)],u,vcap,inv_b)[t] for y in range(b)] for t in range(u)]
        def dy(z): return [proj(row,b,ycap,inv_u) for row in z]
        z=[[complex(rng.randrange(-8,9),rng.randrange(-8,9))/5 for _ in range(b)] for _ in range(u)]
        x1,x2=du(dy(z)),dy(du(z))
        assert max(abs(x1[v][y]-x2[v][y]) for v,y in product(range(u),range(b)))<1e-10
        a1,a2=du(z),dy(z)
        for v,y in product(range(u),range(b)):
            assert abs(z[v][y]-(a1[v][y]+a2[v][y]-x1[v][y]+(z[v][y]-a1[v][y]-a2[v][y]+x1[v][y])))<1e-10
        base_u=proj([1]+[0]*(u-1),u,vcap,inv_b)
        base_b=proj([1]+[0]*(b-1),b,ycap,inv_u)
        assert abs(l2(base_u)-len(vcap)/u)<1e-10
        assert abs(l2(base_b)-len(ycap)/b)<1e-10
        rv=[0]+[(rng.randrange(7)/7) for _ in range(u-1)]
        assert sum(rv[v]*abs(base_u[v])**2 for v in range(u))<=sum(rv)*(len(vcap)/u)**2+1e-10
        hs=sum(l2(proj([int(t==y) for t in range(b)],b,ycap,inv_u)) for y in ybad)
        assert abs(hs-len(ycap)*len(ybad)/b)<1e-10
        for v,y in product(range(1,u),range(b)):
            d=gcd(y,b)
            x=v+u*((y-v)*inv_u%b)
            assert gcd(x,u*b)==d and gcd(x//d,u*b//d)==1
            assert abs(e(u*b,x*pow(13,-1,u*b))-e(u*b//d,(x//d)*pow(13,-1,u*b//d)))<1e-10
            tot+=1
print("joint projector / CRT stripe checks:",tot)
cnt=list(product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625"))))
mus,mbe,D=map(F,(".016",".115",".126"))
out=[]
for z,s,q in cnt:
    p=q-s
    h=z+s+q-1
    out.append((D+s+h-2*z,mbe-D+s-z,p+2*mus+s-3*z,p+2*mus+mbe+2*h-3*z,p+mus+mbe+2*h-3*z,(mus+p-z)/2))
e_max=tuple(max(row[j] for row in out) for j in range(6))
assert e_max==tuple(map(F,("-.00108","-.000765","-.27535","-.155265","-.171265","-.00567")))
print("exact endpoint maxima:",[float(t) for t in e_max])
