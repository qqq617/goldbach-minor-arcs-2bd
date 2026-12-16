"""Exact finite signed shared-prime transform, apertures, and rational edges."""
from fractions import Fraction as F
from collections import Counter
from math import gcd
from random import Random
from itertools import product
RNG=Random(4718120)
prime_cases=0
units=0
nonunits=0
for d,Q1,Q2,A in ((5,7,11,3),(17,11,13,2),(19,7*11,13*17,3)):
    q1,q2=d*Q1,d*Q2
    L=d*Q1*Q2
    js=list(range(1,6*d))+[RNG.randrange(1,4*L) for _ in range(60)]
    for j in js:
        if gcd(j,Q1*Q2)!=1:
            continue
        for k1,k2 in [(2,3),(d,1),(1,d),(d,2*d),(-3,2),(d,-d)]:
            z1,z2=A*k1,A*k2
            lhs=Counter()
            r=(-j*pow(Q2,-1,Q1))%Q1
            for v1 in range(r,q1,Q1):
                v2=(v1*Q2+j)//Q1%q2
                if gcd(v1,q1)==gcd(v2,q2)==1:
                    exponent=(-z1*pow(v1,-1,q1)*Q2+z2*pow(v2,-1,q2)*Q1)%L
                    lhs[exponent]+=1
            rhs=Counter()
            if j%d:
                la1=-A*Q2*pow(d*Q1,-1,j)%j
                la2=-A*Q1*pow(d*Q2,-1,j)%j
                B1=(d*Q1*la1+A*Q2)//j
                B2=(d*Q2*la2+A*Q1)//j
                assert B1*j==d*Q1*la1+A*Q2 and B2*j==d*Q2*la2+A*Q1
                for r in range(2,d):
                    x1=-A*Q2*pow(j*Q1*r,-1,d)%d
                    x2=-A*Q1*r*pow(j*Q2,-1,d)%d
                    Y1=(B1+x1*Q1)%d
                    Y2=(B2+x2*Q2)%d
                    assert (x1*x2-A*A*pow(j,-2,d))%d==0
                    assert (j*Y1*Y2-A*(Q1*Y1+Q2*Y2))%d==0
                    assert (Y1*Y2)%d!=0
                    rhs[(k1*(B1+x1*Q1)*Q2+k2*(B2+x2*Q2)*Q1)%L]+=1
                # Excluded r=1 is exactly the boundary Y1=Y2=0.
                assert (B1-A*Q2*pow(j,-1,d))%d==0
                assert (B2-A*Q1*pow(j,-1,d))%d==0
                units+=1
            else:
                la1=-A*Q2*pow(Q1,-1,d*j)%(d*j)
                la2=-A*Q1*pow(Q2,-1,d*j)%(d*j)
                B1=(Q1*la1+A*Q2)//(d*j)
                B2=(Q2*la2+A*Q1)//(d*j)
                assert B1*d*j==Q1*la1+A*Q2 and B2*d*j==Q2*la2+A*Q1
                for r in range(1,d):
                    x1=-A*Q2*r*pow(Q1,-1,d)%d
                    x2=A*Q1*r*pow(Q2,-1,d)%d
                    Y1=(d*B1+x1*Q1)%d
                    Y2=(d*B2+x2*Q2)%d
                    assert (Q1*Y1+Q2*Y2)%d==0 and (Y1*Y2)%d!=0
                    rhs[(k1*(d*B1+x1*Q1)*Q2+k2*(d*B2+x2*Q2)*Q1)%L]+=1
                nonunits+=1
            assert lhs==rhs,(d,Q1,Q2,A,j,k1,k2,lhs,rhs)
            prime_cases+=1
print("exact covariance cases",prime_cases,"j unit",units,"d|j",nonunits)

def cent(n,m):
    return (n+m//2)%m-m//2

aperture=0
nonexception=0
multi=0
for d,s,t in ((31,143,221),(41,7*17,11*13),(53,13*19,11*23),(83,23*29,17*37)):
    if gcd(s,t)!=1 or gcd(d,s*t)!=1:
        continue
    for H in (12,19,27,38,50):
        D=2*d//H
        bad=any((s*b-t*c)%d==0 and s*b!=t*c
            for b,c in product(range(-D,D+1),repeat=2)
            if b and c)
        for _ in range(250):
            B=RNG.randrange(d*s*t)
            hits=[(x,cent(B+x*s*t,d*s),cent(B+x*s*t,d*t)) for x in range(d)]
            hits=[(x,a,b) for x,a,b in hits if abs(a)*H<=d*s and abs(b)*H<=d*t]
            if not bad:
                assert len(hits)<=1
                nonexception+=1
            for x,a,b in hits:
                for y,c,e in hits:
                    if x==y:
                        continue
                    multi+=1
                    assert (a-c)%s==(b-e)%t==0
                    bs,bt=(a-c)//s,(b-e)//t
                    assert 0<abs(bs)<=D and 0<abs(bt)<=D
                    assert (s*bs-t*bt)%d==0 and s*bs!=t*bt
            aperture+=1
print("aperture cases",aperture,"nonexceptional",nonexception,"multi-hit witness pairs",multi)
limits=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
   [("0.266975","0.267177"),("0.498325","0.498527"),
    ("0.061649","0.061851"),("0.211499","0.215501"),("0","0.001965")]]):
    l=d+j;s=pi+eta-l;h=y+s+pi+eta-1;f=y-l
    limits.append({
      "original low/cross": h-s/2-F(".0025"),
      "longed hi diag H":f+y+2*h-2*s+F(".010"),
      "longed hi diag S":f+y-s+F(".020"),
      "exceptional d proportion":y-2*h+F(".010"),
      "integer equality":f+4*h-y-2*s,
    })
for name in limits[0]:
    r=max(a[name] for a in limits)
    assert r<0
    print(name,r,f"{float(r):.7f}")
