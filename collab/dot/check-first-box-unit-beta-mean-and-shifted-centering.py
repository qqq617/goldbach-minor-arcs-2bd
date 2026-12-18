#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
from cmath import exp,pi
from random import Random

e=lambda a:exp(2j*pi*a)
urows=0
for p,r in ((5,7),(5,11),(7,11)):
    q=p*r
    units=[a for a in range(q) if gcd(a,q)==1]
    for nu in range(-q,q+1):
        exact=F(1 if nu%p==0 else -1,p-1 if nu%p else 1)*F(1 if nu%r==0 else -1,r-1 if nu%r else 1)
        val=sum(e(a*nu/q) for a in units)/len(units)
        assert abs(val-float(exact))<1e-9
        urows+=1

rng=Random(4447)
srows=0
for p,r in ((5,7),(5,11),(7,11),(11,13)):
    q=p*r
    for bp,br,dilation,sgn in product(range(1,p),range(1,r),(1,2,3),(-1,1)):
        if gcd(dilation,q)>1:continue
        mp=sgn*dilation*pow(bp,-1,p)%p
        mr=sgn*dilation*pow(br,-1,r)%r
        weights={M:F(rng.randrange(-8,9),23) for M in range(-2*q-1,2*q+2)}
        active=sum(w for M,w in weights.items() if M%p==mp and M%r==mr)
        mean_unit=sum(w for M,w in weights.items() if gcd(M,q)==1)/((p-1)*(r-1))
        double_c=sum(w*(int(M%p==mp)-F(1,p))*(int(M%r==mr)-F(1,r)) for M,w in weights.items())
        singles=(sum(w*(int(M%p==mp)-F(1,p)) for M,w in weights.items())/r+
                 sum(w*(int(M%r==mr)-F(1,r)) for M,w in weights.items())/p)
        total=sum(weights.values())
        mean_u=total/q
        extra=sum(w for M,w in weights.items() if M%q==0)
        ap_err=sum(
            (sum(w for M,w in weights.items() if M%ell==0)-total/ell)/((p-1)*(r-1))
            for ell in (p,r))
        # Exact without assuming prime-period equidistribution for these toy weights.
        corr=(mean_u-extra)/((p-1)*(r-1))+ap_err
        assert active-mean_unit==double_c+singles+corr and mean_u-mean_unit==corr
        srows+=1


# Exhaust the β digits of the exact root once the authentic first root is fixed.
# Included: p^2|c, c sharing t, and t0 itself nonunit at c.
complete=base_compatible=shared_nonunit=role_square=0
for p,r,pp,rp in ((7,11,13,17),(11,13,17,19)):
    for t,fac in product((1,4,8,9,27),(1,2,3,4,9,p,3*p)):
        c=p*rp*fac
        if gcd(c,r*pp)>1:continue
        h=gcd(c,t)
        t0=t//h
        C=c//p
        C0=C//h
        c0=c//h
        alpha=pow(p*pp,-1,t) if t>1 else 0
        for x in range(0,min(c,8)):
            if gcd(x,c)>1:continue
            xi=t0*x+c0*alpha+c*t0
            u=5*pow(pp*x,-1,c)%c
            for a,b in product(range(-2,3),range(-2,4)):
                eta=u+C*a+b
                base=(eta-u)%C==0
                determinant=pp*xi*eta-5*t0
                actual=[beta for beta in range(p*r)
                        if (eta-r*5*pow(r*pp*x,-1,c)-C*beta)%(c*r)==0]
                candidate=[]
                if base:
                    assert determinant%C0==0
                    K=determinant//C0
                    candidate=[beta for beta in range(p*r)
                               if (eta-C*beta)%r==0 and (K-h*pp*xi*beta)%p==0]
                    assert len(candidate)==1
                    assert (candidate[0]-(eta-u)//C)%p==0
                    base_compatible+=1
                    shared_nonunit+=gcd(t0,c)>1
                    role_square+=c%(p*p)==0
                assert actual==candidate
                complete+=1
assert min(base_compatible,shared_nonunit,role_square)>0
print(f"{complete} exhaustive beta-root rows, {base_compatible} compatible, {shared_nonunit} genuine shared-t0 and {role_square} p-square")

corn=[]
for X,Y,D,p,e0 in product(*[tuple(map(F,a)) for a in [
    ('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),
    ('.49995','.50000'),('.06245','.06250')]]):
    N=X+Y;B=p+e0-D
    f=N-B;H=2*D-(1-N-B)
    expmax=F(0)
    for j,k,u in product(range(3),repeat=3):
        ju=max(0,u+j-2)
        left=max(0,f/2+D*(F(j+k,2)-1))
        right=max(0,D*(F(u+j+k,2)-1)-H/2)
        expmax=max(expmax,left+right-D*(k+ju))
    assert expmax<=f/2
    corn.append((2*D-F('.5')+f/2,f+H-2*D))
assert list(map(max,zip(*corn)))==[F('-.076000'),F('-.179800')]
print(f"{urows} finite unit-beta rows, {srows} signed two-center and remainder identities, 32 exact corners")
