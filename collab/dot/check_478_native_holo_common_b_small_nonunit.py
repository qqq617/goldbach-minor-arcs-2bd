from itertools import product
from math import gcd
from fractions import Fraction as F

def sfdiv(n):
    return [d for d in range(1,n+1) if n%d==0 and all(d%(p*p) for p in range(2, int(d**.5)+1))]

r,s=5,7
p=r*s
counts=[0,0,0,0]
for b,A,B,g,e,h in product((-24,-18,-12,6,8,9,12,18,24,36), (2,3,4,6,8,9,11,12,18,22,27,36,66,108), range(1,25), (1,2), (-1,1), (-3,1,2)):
    assert gcd(b,p)==gcd(A,p)==gcd(h,p)==1
    a=e*(B-g*b)
    d1=gcd(B,b)
    for D in sfdiv(A):
        ds=gcd(D,b); df=D//ds
        if A%d1: 
            for j in range(-3,4):
                assert (-A-B*j)%b!=0
            continue
        bb,BB,AA=b//d1,B//d1,A//d1
        d3=ds//gcd(ds,BB)
        z=ds//d3
        tau=next(k for k in range(p*d3) if k%r==1 and k%s==0 and k%d3==0)
        hb=next(k for k in range(p*d3) if k*h%p==1 and k%d3==0)
        Mt=abs(bb)*p*d3
        X=BB-g*bb*tau
        ell0=df*z
        ca=gcd(AA,Mt)
        assert d1*ca%d3==0 if d1%d3==0 else True
        AA2, M2=AA//ca,Mt//ca
        conditions = d1%d3==0 and AA%z==0 and gcd(z,bb)==1
        if conditions:
            Ds=d1*ca//d3
            assert gcd(A,b)%Ds==0 and M2==abs(b)//Ds*p and gcd(AA2,M2)==1
            assert gcd(ell0,Mt)==1
        # Choose at least a true solution to the modular RHS when admitted.
        jbar=(-AA*pow(X,-1,Mt)-e*b*hb)%Mt if gcd(X,Mt)==1 else 0
        for j in (-2,-1,0,1,2,jbar,jbar+Mt):
            d=(-A-B*j)
            lhs=False
            if d%b==0:
                mu=e*(d//b)
                J=e*mu+g*j
                lhs=(B%D==0 and mu%D==0 and (J*h-a)%r==0 and (h*mu-B)%s==0)
            rhs=conditions and BB%ell0==0 and gcd(X,Mt)==1 and (X*(j+e*b*hb)+AA)%Mt==0
            assert lhs==rhs,(b,A,B,g,e,h,D,j)
            counts[0]+=1
            if rhs:
                counts[1]+=1; counts[2]+=d3>1; counts[3]+=z>1
                for nu in (-9,-2,0,1,2,14):
                    q=M2//gcd(nu,M2)
                    v=nu//(M2//q)
                    assert gcd(v,q)==1
                    # Equality before/after conductor reduction and h shift.
                    N0=F(-AA*nu*pow(X,-1,Mt),Mt)
                    N1=F(-AA2*v*pow(X,-1,q),q)
                    assert (N0-N1).denominator==1
                    H0=F(-nu*e*b*hb,Mt)
                    H1=F(-nu*e*(1 if b>0 else -1)*d1*pow(d3,-1,p)*pow(h,-1,p),p)
                    assert (H0-H1).denominator==1
print("equivalence, admitted, active shared, passive shared:",counts)
assert counts[1] and counts[2] and counts[3]
