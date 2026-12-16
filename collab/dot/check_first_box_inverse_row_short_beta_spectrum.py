from fractions import Fraction
from cmath import exp, pi
from itertools import product
from math import gcd

def e(x):
    return exp(2j*pi*x)

checks=0
for u,beta in product((5,7,11),(8,9,13)):
    if gcd(u,beta)>1:continue
    for gam in range(beta):
        xis=[]
        for p,q in ((17,19),(17,23),(19,23)):
            Q=p*q
            for a,b in product(range(1,8),range(1,7)):
                B=a*q-b*p
                if (B-gam*Q)%beta:continue
                nu=(B-gam*Q)//beta
                assert gcd(nu,Q)==1
                assert Fraction(B,Q)==gam+Fraction(beta*nu,Q)
                xis.append((nu*pow(Q,-1,u)%u, complex(a,b)))
        f=[0]+[Fraction(i+1,u) for i in range(u-1)]
        mean=sum(f)/(u-1)
        f=[0]+[x-mean for x in f[1:]]
        psi=[sum(f[x]*e(x*t/u) for x in range(u)) for t in range(u)]
        J=[sum(b.conjugate()*psi[(t-v)%u] for v,b in xis) for t in range(u)]
        rhs=u*sum(abs(f[x]*sum(b*e(x*v/u) for v,b in xis))**2 for x in range(u))
        assert abs(sum(abs(z)**2 for z in J)-rhs)<1e-7*(1+rhs)
        assert abs(sum(J))<1e-8*(1+sum(abs(z) for z in J))
        checks+=1
for z,s,q in product((.28995,.29005),(.29989,.300185),(.5624,.5625)):
    h=z+s+q-1
    scale=2*h-s
    first=q-2*z
    second=.115+s+h-2*z
    assert max(first,second)/2+scale<-.00069
    assert max(first,.120+s+h-2*z)+scale<-.00168
print(checks, "affine-shear and exact finite center Parseval cases")


