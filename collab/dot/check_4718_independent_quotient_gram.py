"""Finite exact phase checks, not analytic bounds or offdiagonal estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng = Random(471818)
checks = 0
for d,Q1,Q2 in ((5,7,11),(11,5,17),(7,5*11,13*17)):
    q1,q2=d*Q1,d*Q2
    L=d*Q1*Q2
    j_list = [0,d,Q1,Q2,-1,-d]+[rng.randrange(1,L+1) for _ in range(300)]
    for j in j_list:
        for z1,z2 in ((3,2),(d,3),(3,2*d),(d,2*d),(Q1,2)):
            # x1 Q2 - x2 Q1 + j = 0 mod L. One integer lift of x2 suffices.
            lhs=Counter()
            r1=(-j*pow(Q2,-1,Q1))%Q1
            for x1 in range(r1,q1,Q1):
                x2=(x1*Q2+j)//Q1%q2
                assert (x1*Q2-x2*Q1+j)%L==0
                if gcd(x1,q1)==gcd(x2,q2)==1:
                    phase=(-z1*pow(x1,-1,q1)*Q2+z2*pow(x2,-1,q2)*Q1)%L
                    lhs[phase]+=1
            if gcd(j,Q1*Q2)>1:
                assert not lhs
                checks+=1
                continue
            nu1=z1*Q2*pow(Q1,-1,d)%d
            nu2=z2*Q1*pow(Q2,-1,d)%d
            exclusive=(z1*Q2*pow(d*j,-1,Q1)*(L//Q1)+
                       z2*Q1*pow(d*j,-1,Q2)*(L//Q2))%L
            rhs=Counter((exclusive+(L//d)*(-nu1*pow(t,-1,d)+nu2*pow(t+j,-1,d)))%L
                         for t in range(1,d) if (t+j)%d)
            assert lhs==rhs
            if j%d==0:
                assert sum(lhs.values())==d-1   # exponents realize the Ramanujan sum
                if nu1==nu2:
                    assert lhs=={exclusive:d-1}
                else:
                    assert len(lhs)==d-1 and all(v==1 for v in lhs.values())
            else:
                ij=pow(j,-1,d)
                rs=Counter((exclusive+(L//d)*ij*(nu1+nu2-nu1*pow(y,-1,d)-nu2*y))%L
                           for y in range(1,d))
                rs[exclusive]-=1
                assert lhs==+rs
                if j>0:
                    G=z1*Q2*Q2+z2*Q1*Q1
                    J=j*L
                    common=(G-G*pow(d*Q1*Q2,-1,j)*(J//j))%J
                    ms=Counter((common-(J//d)*ij*(nu1*pow(y,-1,d)+nu2*y))%J
                               for y in range(1,d))
                    ms[(common-(J//d)*ij*(nu1+nu2))%J]-=1
                    assert Counter({a*j:b for a,b in lhs.items()})==+ms
            checks+=1
print("CRT and signed d covariance cases",checks)

# Check quotient injection and g times n flattening at representative small scales.
inject=0
for d,S,U,K in ((17,19,13,150),(23,17,13,170),(31,19,17,200)):
    q=d*S*(S+4)
    ps=[p for p in (5,7,11,13,17,19) if p<=U and gcd(p,q)==1]
    assert U*K<q
    seen={}
    for u,k in product(ps,range(-K,K+1)):
        if k%u==0:
            continue
        gamma=k*pow(u,-1,q)%q
        # Opposite signs can double the raw K threshold; the physical audit assumes
        # the exact sufficient bound (max(k)-min(k))*U<q.
        if gamma in seen:
            uu,kk=seen[gamma]
            assert k*uu==kk*u
        seen[gamma]=(u,k)
        inject+=1
    for g in (2,3,5,7):
        if gcd(g,q)!=1:
            continue
        for n,z in product((-5,0,7),(5,11)):
            l=Counter((n*x-g*z*pow(x,-1,q))%q for x in range(q) if gcd(x,q)==1)
            r=Counter((g*n*x-z*pow(x,-1,q))%q for x in range(q) if gcd(x,q)==1)
            assert l==r
print("quotient injection rows",inject)

limits=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
   [("0.266975","0.267177"),("0.498325","0.498527"),
    ("0.061649","0.061851"),("0.211499","0.215501"),("0","0.001965")]]):
    l=d+j;s=pi+eta-l;h=y+s+pi+eta-1;f=y-l
    limits.append({
      "longed diagonal H": f+y+2*h-2*s,
      "longed diagonal S": f+y-s,
      "u ratio inject":f+y-s,
      "u-div signed norm":h-(s+f)/2,
      "zero physical support":2*h-y-s,
      "small gcd volume":s+h-2*y+F(".005"),
      "n0 nonprimitive":2*h-2*(pi-d),
    })
for name in limits[0]:
    r=max(a[name] for a in limits)
    assert r<0
    print(name,r,f"{float(r):.7f}")
