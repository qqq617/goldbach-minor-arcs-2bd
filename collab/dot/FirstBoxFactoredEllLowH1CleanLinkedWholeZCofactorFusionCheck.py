from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,m):
    return pow(a,-1,m) if m>1 else 0

def divs(n):
    return [a for a in range(1,n+1) if n%a==0]

def mobius(n):
    a=2; out=1
    while a*a<=n:
        if n%a==0:
            n//=a
            if n%a==0:
                return 0
            out=-out
        a+=1
    return out*(-1 if n>1 else 1)

def crt(ns, ps):
    P=1
    for p in ps:
        P*=p
    return sum(n*(P//p)*inv(P//p,p) for n,p in zip(ns,ps))%P

counts={"direct":0,"divisor_routes":0,"unit":0,"fusion":0,"origin":0}
for d in range(1,44):
    for B in range(-100,101):
        assert sum(mobius(c) for c in divs(d) if B%c==0)==int(gcd(B,d)==1)
        counts["unit"]+=1

p0,p1,p2=11,13,17
PA=p1*p2
PS=PA*p0
for d,w,delta1,delta2 in product((1,5,8,9,12,19,25,27,49),(-19,-7,-1,1,43,191),
                                 (-3,-1,1,4),(-5,-2,2,3)):
    D=crt([inv(delta1,p1),inv(delta2,p2)],[p1,p2])
    for gamma0,g in product((1,p0),divs(PA)):
        PP=PA//g
        gamma=gamma0*g
        for B in range(-37,38):
            uniq=[]
            for u in range(d):
                if gcd(u,d)!=1:
                    continue
                Au=PP*u-d*gamma0*w*inv(d*d,PP)*D
                if (B+Au)%(d*PP)==0:
                    eps=F(-B*PS,PP*gamma)
                    assert eps==F(-B*p0,gamma0)
                    uniq.append(u)
            truth=(gcd(B,d)==1 and
                   (gamma0*w-d*B*delta1)%(p1 if PP%p1==0 else 1)==0 and
                   (gamma0*w-d*B*delta2)%(p2 if PP%p2==0 else 1)==0)
            assert len(uniq)==int(truth)
            counts["direct"]+=1
            by_divisor=0
            for az in divs(d):
                c=d//az
                if B%c:
                    continue
                b=B//c
                if (b-az*gamma0*w*inv(d*d,PP)*D)%PP:
                    continue
                e1=F(-b*c*PS,PP*gamma)
                jac=F(c*PS,gamma)
                assert e1==F(-B*p0,gamma0)
                assert az*jac==F(d*PS,gamma)
                by_divisor+=mobius(c)
                counts["divisor_routes"]+=1
            assert by_divisor==int(truth)
    for gamma0,B in product((1,p0),range(-37,38)):
        active1=(gamma0*w-d*B*delta1)%p1==0
        active2=(gamma0*w-d*B*delta2)%p2==0
        lhs=0
        for g in divs(PA):
            PP=PA//g
            if PP%p1==0 and not active1:
                continue
            if PP%p2==0 and not active2:
                continue
            lhs+=F(mobius(g),g)
        assert lhs==(int(active1)-F(1,p1))*(int(active2)-F(1,p2))
        counts["fusion"]+=1
    # The exact z=0 extension is independent of gamma and keeps c_d(0).
    c0=sum(gcd(u,d)==1 for u in range(d))
    assert sum(mobius(gamma)*c0 for gamma in divs(PS))==0
    counts["origin"]+=1
print(counts)
