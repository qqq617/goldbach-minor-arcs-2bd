"""Exact arithmetic and finite Fourier checks for the centered lambda selector."""
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product

def ef(n,u):return exp(2j*pi*(n%u)/u)

transforms=selectors=ratios=0
for u,p,l,A in product([7,11,13,17],[5,19],[2,3],[23,29]):
    taup=(-A*pow(l*p,-1,u))%u
    for padded in [False,True]:
        vals=[complex((j*p+l)%9,(A*j+p)%5) for j in range(u)]
        if padded: vals[0]=0
        z=[sum(v*ef(la*j,u) for j,v in enumerate(vals)) for la in range(u)]
        direct=abs(vals[taup])**2
        compl=sum(z[x]*z[y].conjugate()*ef((y-x)*taup,u)
                  for x,y in product(range(u),repeat=2))/(u*u)
        assert abs(direct-compl)<1e-8
        H=sum(map(lambda v:abs(v)**2,vals))/u
        off=sum(z[x]*z[y].conjugate()*ef((y-x)*taup,u)
                for x,y in product(range(u),repeat=2) if x!=y)/(u*u)
        assert abs(direct-H-off)<1e-8
        transforms+=1
        for J in [1,2,3]:
            edges=[(x,y) for x,y in product(range(u),repeat=2)
                   if 0<min((taup*(x-y))%u,(taup*(y-x))%u)<=J]
            assert max(sum(x==c for x,y in edges) for c in range(u))<=2*J
            assert max(sum(y==c for x,y in edges) for c in range(u))<=2*J
            sector=sum(z[x]*z[y].conjugate()*ef((y-x)*taup,u)
                       for x,y in edges)/(u*u)
            assert abs(sector)<=2*J*H+1e-8
            selectors+=1
        for L in [1,2,3]:
            edges=set()
            for x,v,w in product(range(1,u),range(-L,L+1),range(-L,L+1)):
                if v and w:
                    y=(v*x*pow(w,-1,u))%u
                    if x!=y: edges.add((x,y))
            assert max(sum(x==c for x,y in edges) for c in range(u))<=4*L*L
            assert max(sum(y==c for x,y in edges) for c in range(u))<=4*L*L
            ratios+=1

corners=[]
for z,s,q in product(map(Q,['.28995','.29005']),map(Q,['.29989','.300185']),map(Q,['.5624','.5625'])):
    f=z+s-q
    h=z+s+q-1
    corners.append((f+h-z,f+h-z+Q('.1095'),f+h-z+2*Q('.0547')))
worst=tuple(max(row[i] for row in corners) for i in range(3))
assert worst==tuple(map(Q,['-.109580','-.000080','-.000180']))
print(f'{transforms} exact Fourier/center checks, {selectors} Schur strip checks, {ratios} ratio degrees')
print('corner bounds:', *worst)
