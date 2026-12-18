from fractions import Fraction as F
from itertools import product
from math import gcd, sqrt
from cmath import exp, pi

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
P,th,cut=F(".018"),F(7,64),F(".040")
mx={}
for x,y,d,p,e in product(*frame):
    n=x+y; B=p+e-d; h=n+d+p+e-1; f=n-B
    k=B+3*d-n; Y=h+2*d
    base=P/2+h+d+(B+f)/2-3*n/2
    vals={
       "constant":base,
       "product":base+(k-h-2*d)/2+th*cut,
       "smallest-dual-scale":Y-3*d,
       "Euler-drop-absorption":d*(2*th-1),
    }
    assert k-h-2*d==d-f-h
    for label,num in vals.items(): mx[label]=max(mx.get(label,num),num)
for label,num in mx.items():
    assert num<0
    print(f"{label}: {float(num):.12f} [{num}]")

def inv(z,p): return pow(z,-1,p)
def e(z,p): return exp(2j*pi*(z%p)/p)
def charmap(p):
    g=next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
    return {pow(g,j,p):j for j in range(p-1)}
floor=gauss=types=0
for p in (3,5,7,11):
    G=charmap(p)
    for c in range(p-1):
        ch={i:e(c*G[i],p-1) for i in G}
        for a in (2,3,4):
            if p**a>3500: continue
            m=p**a
            for u,v in ((1,1),(2,1),(1,2),(p+1,2*p+1)):
                if gcd(u*v,p)>1: continue
                z=sum(ch[x%p]*e(u*x+v*inv(x,m),m) for x in range(1,m) if x%p)
                assert abs(z)<=2*sqrt(m)+1e-8*sqrt(m)
                floor+=1
        for b in range(1,p-1):
            after=int((b+c)%(p-1)!=0)+int((c-b)%(p-1)!=0)
            assert after in (0,1,2)
            if after==0:
                assert (2*c)%(p-1)==0
            types+=1
    for x,n in product(range(1,p), repeat=2):
        lhs=e(x*n,p)
        rhs=0j
        for c in range(p-1):
            tau=sum(e(-c*G[z],p-1)*e(z,p) for z in G)
            rhs += tau*e(c*G[x*n%p],p-1)/(p-1)
        assert abs(lhs-rhs)<1e-10
        gauss+=1
print("32 corners; tame character cells, stationary-sum cells, expansion checks:",types,floor,gauss)
