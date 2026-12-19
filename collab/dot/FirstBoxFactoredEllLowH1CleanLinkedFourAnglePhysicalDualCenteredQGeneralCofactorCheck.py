from fractions import Fraction as F
from cmath import exp, pi
from math import gcd,lcm
def us(n):return [x for x in range(n) if gcd(x,n)==1]
def ds(n):return [x for x in range(1,n+1) if n%x==0]
def e(x,n):return exp(2j*pi*((x%n)/n))
def mu(n):
    t=1
    for p in range(2,n+1):
        if n%p:continue
        n//=p;t=-t
        if n%p==0:return 0
    return t
cs=[(1,lambda x:1),(3,lambda x:[0,1,-1][x%3]),
     (5,lambda x:[0,1,-1,-1,1][x%5]),(7,lambda x:[0,1,1,-1,1,-1,-1][x%7])]
G=0;B=0;N=0
for m,chi in cs:
    tau=sum(chi(x)*e(x,m) for x in us(m))
    for u in range(1,29):
        d=m*u
        for Z in [-54,-20,-6,-1,1,6,20,54]:
            lhs=sum(chi(v)*e(Z*v,d) for v in us(d))
            rhs=sum(mu(a)*chi(a)*(u//a)*tau*chi(Z//(u//a)).conjugate()
                    for a in ds(u) if gcd(a,m)==1 and Z%(u//a)==0)
            assert abs(lhs-rhs)<1e-9
            G+=1
for U in range(1,26):
    for g in range(1,2*U):
        for z in range(1,37):
            raw=sum((F(w,u) for u in range(U,2*U) if u%g==0 for w in ds(gcd(u,z))),F())
            up=3*sum((F(w,lcm(w,g)) for w in ds(z) if w<2*U),F())
            assert raw<=up and up<=3*len(ds(z))*F(gcd(g,z),g)
            B+=1
for J in range(1,31):
    for g in range(1,26):
        estimate=sum((F(gcd(v,g),g) for v in range(-J,J+1) if v),F())
        assert estimate<=F(2*J*len(ds(g)),g)
        N+=1
print(dict(induced=G,lcm=B,nu=N))
