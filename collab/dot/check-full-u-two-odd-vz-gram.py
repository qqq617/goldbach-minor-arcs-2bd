"""Exact true-unit double completion and both-odd-V∩Z endpoint checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

u,R,p,q,pe,qe=11,31,17,19,23,29
D,De=p*q,pe*qe
assert all(gcd(R,j)==1 and j!=u for j in (p,q,pe,qe))
reads=signs=shifts=0
for x,xp,d,de in product(range(u),range(u),(-3,-2,-1,1,2,3),(-3,-2,-1,1,2,3)):
    # Indeed D is a unit mod u, but not mod uq. Use the two
    # original separate phases before forming the common read.
    An=q*(x-xp)*pow(D,-1,u)+u*d*pow(p,-1,q)
    At=qe*xp*R*pow(De,-1,u)+u*R*de*pow(pe,-1,qe)
    nq=(-An)%(u*q)
    te=(-At)%(u*qe)
    for nu in (nq-u*q,nq,nq+u*q):
        assert (p*nu+x-xp)%u==0
        assert (p*nu+u*d)%q==0
        if abs(nu)<u:
            assert p*nu+u*d!=0
        reads+=1
    for kap in (te-u*qe,te,te+u*qe):
        assert (pe*kap+xp*R)%u==0
        assert (pe*kap+u*R*de)%qe==0
        assert pe*kap+u*R*de!=0
        reads+=1
    for n,t in ((7,3),(-11,-2),(0,0)):
        old=F((x-xp)*n*pow(D,-1,u)+xp*R*t*pow(De,-1,u),u)
        old+=F(n*d*pow(p,-1,q),q)+F(R*t*de*pow(pe,-1,qe),qe)
        assert old==F(n*An,u*q)+F(t*At,u*qe)
        signs+=1

for gp,gq,K,t in product(range(-(p//2),p//2+1,4),range(-(q//2),q//2+1,4),
                           range(-1,2),range(-5,6)):
    n=D*K+q*gp+p*gq
    ne=F(De*n,D)-R*t
    V=D*t
    assert F(n,D)-ne/De==F(R*V,D*De)
    assert (n*pow(p,-1,q)-gq)%q==0
    shifts+=1

corners=[]
for z,s,Q in product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))):
    h=z+s+Q-1
    assert h<s and h>F(".0027")
    corners.append(z-2*h+6*F(".0027"))
assert max(corners)==F(".001670")
print(reads,"signed Poisson locks;",signs,"phase identities;",shifts,
      "exact gate returns; worst endpoint +.001670")
