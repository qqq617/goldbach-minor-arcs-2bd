from fractions import Fraction as F
from itertools import product
from math import gcd
from cmath import exp,pi

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
w={}
for x,y,d,p,e in product(*frame):
    N=x+y; B=p+e-d; L=N-B; H=N+d+p+e-1
    vals={"restored R rows":-d,"other R axis seed":H-d,
          "third prime cutoff":L-d,"w divisor plus free other prime":d-N}
    for k,v in vals.items(): w[k]=max(w.get(k,v),v)
for k,v in w.items():
    assert v<0
    print(k,f"{float(v):.12f}",v)

r,rp,p,pp=5,7,11,13
R=r*rp; S=p*pp; Q=R*S; n1=p*r; n2=pp*rp
phases=grid=single=shared_S=lift=0
for nu,w,ag,A in product(range(2,21),range(13,70),(2,3,4),range(11,37)):
    if gcd(w,ag*S)>1 or gcd(A,Q)>1 or gcd(w,R)==1:continue
    v=w+ag*nu
    if gcd(v,R*w)>1:continue
    c=R*w; x=(nu+w*pow(ag,-1,c))%c
    assert gcd(x,c)==1
    for h,k in ((-3,2),(4,-1),(0,2),(-3,0),(0,0)):
        n=h*n2-k*n1
        lhs=F(A*n*pow(S*x,-1,c),c)-F(A*n,nu*Q*w)
        rhs=F(-A*ag*h*pow(r*w,-1,p*v),p*v)-F(A*h,nu*p*r*v)
        rhs+=F(A*ag*k*pow(rp*w,-1,pp*v),pp*v)+F(A*k,nu*pp*rp*v)
        assert (lhs-rhs).denominator==1
        phases+=1
    x1=-A*ag*pow(r*w,-1,p*v)%(p*v)
    x2=A*ag*pow(rp*w,-1,pp*v)%(pp*v)
    for i,j in ((-3,0),(1,1),(0,3)):
        u=x1+i*p*v;t=x2+j*pp*v
        assert (u*r*nu-A)%v==0 and (t*rp*nu+A)%v==0
        z1=(u*r*nu-A)//v;z2=(t*rp*nu+A)//v
        j1=u*r-ag*z1;j2=t*rp-ag*z2
        assert nu*j1-w*z1==A and nu*j2-w*z2==-A
        assert v*j1==u*r*w+A*ag and v*j2==t*rp*w-A*ag
        assert j1%p==0 and j2%pp==0 and j1 and j2
        grid+=1
    if w%r==0 and w%rp:
        c0=r*w; y=(nu+w*pow(ag,-1,c0))%c0
        for h,k in ((-3,2),(4,-1),(0,2),(-3,0),(0,0)):
            n=h*n2-k*n1
            lhs=F(A*n*pow(S*rp*y,-1,c0),c0)-F(A*n,nu*Q*w)
            rhs=F(-A*ag*h*pow(r*w,-1,p*v),p*v)-F(A*h,nu*p*r*v)
            rhs+=F(A*ag*k*pow(w,-1,pp*rp*v),pp*rp*v)+F(A*k,nu*pp*rp*v)
            assert (lhs-rhs).denominator==1
            single+=1
    # Equality of the lifted Kloosterman phase on its Rw component.
    for m in (-3,0,2):
        for z in (-7,1,4):
            if gcd(z,c)>1:continue
            assert (F(m*z+A*pow(S*z,-1,c),c)
                    -F(S*m*pow(S,-1,c)*z+A*pow(S*z,-1,c),c)).denominator==1
            lift+=1
assert phases and grid and single
print("whole shared-R phases",phases,"integer grids",grid,
      "other R-axis phases",single,"CRT lift rows",lift)

# Shared S on the same-cusp lift: first input divisible by p, second a unit.
for prime,e in product((3,5,7),(2,3)):
    C=prime**e
    for m,a in product((0,1,3,7),(1,2,4)):
        if gcd(a,prime)>1:continue
        z=sum(exp(2j*pi*(prime*m*x+a*pow(x,-1,C))/C)
              for x in range(1,C) if gcd(x,C)==1)
        assert abs(z)<1e-8
        shared_S+=1
print("nonstationary shared-S lifts",shared_S)
