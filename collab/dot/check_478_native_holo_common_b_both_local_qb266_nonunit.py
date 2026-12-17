from fractions import Fraction as F
from itertools import product
from math import gcd

def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:n//=p
        p+=1
    if n>1: yield n

def prod(xs):
    y=1
    for x in xs:y*=x
    return y

r,s,rp,t=5,7,11,13
p=r*s
n=0; asym=0; gated=0
for A,b,d1,d3 in product((6,8,9,12,18,27,36,54,66,108), range(1,65),(1,2,3,4,6,9,12),(1,2,3,6)):
    if gcd(A*b,p)>1 or A%d1 or b%d1 or d1%d3:continue
    Ab,Bb=A//d1,b//d1
    M=Bb*p*d3
    ca=gcd(Ab,M)
    Ds=d1*ca//d3
    Db=gcd(A,b)
    if Db%Ds: raise Exception("density")
    M2=M//ca
    if d3>1 and Bb%d3: asym+=1
    tau=next(x for x in range(p*d3) if x%r==1 and x%s==x%d3==0)
    for qb in range(1,M2//p+1):
        if (M2//p)%qb:continue
        d=M2//(p*qb)
        assert b==Ds*qb*d and M==ca*qb*p*d
        assert (Bb*tau)%qb==0
        f2=(Db//Ds)//gcd(Db//Ds,qb)
        assert d%f2==0
        # Test all three exact d gates before projecting onto units.
        for z in range(1,d+8):
            bb=Ds*qb*z
            mod1=d1//gcd(d1,Ds*qb)
            eqg=(z%f2==0 and gcd(A//Db,(qb//gcd(Db//Ds,qb))*(z//f2))==1)
            assert eqg==(gcd(A,bb)==Db)
            if z%mod1:continue
            B1b=bb//d1
            G=gcd(Ab,B1b*p*d3)
            assert (G==ca)==(gcd(Ab//ca,qb*z)==1)
            gated+=1
        AA=Ab//ca
        assert gcd(AA,qb*p)==1
        for B1,h,nu0 in product(range(1,10),(1,2,3),(1,2,3,4)):
            if gcd(nu0,qb*p)>1:continue
            X=B1-Bb*tau
            if gcd(X,M)>1:continue
            nu=d*nu0
            base=F(-Ab*nu*pow(X,-1,M),M)
            x1=F(-AA*nu0*pow(p,-1,qb)*pow(B1,-1,qb),qb)
            Cr=ca*qb*pow(d3,-1,r)
            assert (X-(B1-Cr*d))%r==0
            xr=F(-AA*nu0*pow(s*qb,-1,r)*pow(B1-Cr*d,-1,r),r)
            xs=F(-AA*nu0*pow(r*qb,-1,s)*pow(B1,-1,s),s)
            assert (base-x1-xr-xs).denominator==1
            n+=1
assert n and asym and gated
print("d valuation gates, reduced phase, differing denominators:",gated,n,asym)
