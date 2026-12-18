#!/usr/bin/env python3
"""Finite identities and rational corner guard for the two-restored prime-d note."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod

def U(p):
    return range(1,p)

def vec(p, terms):
    z = [F(0)]*p
    for a,c in terms:
        z[a%p] += c
    return tuple(z)

def red(v):
    # Rational cyclotomic quotient by 1+X+...+X^(p-1), p prime.
    return tuple(x-v[-1] for x in v[:-1])

def add(a,b, mul=1):
    return tuple(x+mul*y for x,y in zip(a,b))

def scale(a,c):
    return tuple(c*x for x in a)

def mean_centered(p,s,k,jt):
    v = vec(p, [])
    for Q in U(p):
        v = add(v,vec(p,[((k*u-s)*pow(Q,-1,p)+jt*pow(u,-1,p),1) for u in U(p)]))
    return scale(v,F(1,p-1))

means=centers=freq=carriers=poisson=bad=ie=0
for d in [3,5,7,11]:
    # jt = j*xi*h; s spans both singular and nonsingular ell.
    for s,k,jt in product(range(d),range(d),range(d)):
        M = mean_centered(d,s,k,jt)
        if jt==0:
            ex = scale(vec(d, [(0,d-1 if k==0 else -1)]),1 if s==0 else -F(1,d-1))
        elif k==0:
            ex = vec(d,[(0,-1 if s==0 else F(1,d-1))])
        else:
            ex = vec(d,[(0,F(1,d-1))])
            if s:
                ex=add(ex,vec(d, [(jt*k*pow(s,-1,d),F(d,d-1))]))
        assert red(M)==red(ex)
        means+=1
        for Q in U(d):
            G=vec(d,[((k*u-s)*pow(Q,-1,d)+jt*pow(u,-1,d),1) for u in U(d)])
            G=add(G,M,-1)
            H=vec(d,[])
            for u in U(d):
                lam=(k*u-s)%d
                if lam:
                    H=add(H,vec(d,[(lam*pow(Q,-1,d)+jt*pow(u,-1,d),1),
                                  (jt*pow(u,-1,d),F(1,d-1))]))
                    if k:
                        assert (pow(u,-1,d)-k*pow((lam+s)%d,-1,d))%d==0
                        freq+=1
            assert red(G)==red(H)
            centers+=1
    for ell,P,j in product(U(d),U(d),U(d)):
        tau=d-1
        for k in range(-2,3):
            s=ell*pow(P,-1,d)%d
            kap=(k-ell*tau*pow(P,-1,d))%d
            if kap:
                assert (j*kap*pow(s,-1,d)-j*P*k*pow(ell,-1,d)+j*tau)%d==0
                poisson+=1
        t=(-j*P*pow(ell,-1,d))%d
        assert t!=0 and (ell+j*P*pow(t,-1,d))%d==0
        poisson+=1
for d,dp in combinations([3,5,7,11],2):
    for lam,mup in product(U(d),U(dp)):
        # Complete pair period with nonunits separately zero-filled.
        z=vec(d*dp,[])
        for Q in range(d*dp):
            if gcd(Q,d*dp)==1:
                a=dp*lam*pow(Q,-1,d); b=d*mup*pow(Q,-1,dp)
                z=add(z,vec(d*dp,[(a-b,1),(a,F(1,dp-1)),
                                  (-b,F(1,d-1)),(0,F(1,(d-1)*(dp-1)))]))
        # Each local one-coordinate polynomial is a multiple of its prime cyclotomic;
        # test the product quotient by successive prime variables.
        matrix=[[F(0)]*dp for _ in range(d)]
        for r,c in enumerate(z): matrix[(r*pow(dp,-1,d))%d][(r*pow(d,-1,dp))%dp]+=c
        assert all(matrix[a][b]-matrix[-1][b]-matrix[a][-1]+matrix[-1][-1]==0
                   for a,b in product(range(d-1),range(dp-1)))
        centers+=1
primes=(11,13,17,19)
for zpos in combinations(range(4),2):
    missing=[primes[i] for i in zpos]
    active=[primes[i] for i in range(4) if i not in zpos]
    P,Q=prod(active),prod(missing);m=P*Q
    for d,ell in product((3,5,7),(-4,-2,-1,1,2,4)):
        if gcd(ell,m)>1: continue
        for ai,aj in product(range(-2,3),repeat=2):
            if ai==aj: continue
            A=next(A for A in range(P) if A%active[0]==ai%active[0] and A%active[1]==aj%active[1])
            for hxi,tau,k in product(U(d),range(d),(-3,0,2)):
                sp=ell*hxi*pow(P,-1,d)%d;kap=(k-ell*tau*pow(P,-1,d))%d
                for u in U(d):
                    T=(hxi*pow(u,-1,d))%d
                    n=ell*(T+tau+d*A)-P*k
                    assert all((n-ell*(T+tau+d*a))%p==0 for p,a in zip(active,(ai,aj)))
                    assert (-n*pow(m,-1,d)*u+(sp-kap*u)*pow(Q,-1,d))%d==0
                    carriers+=1
                for d0 in (1,d):
                    if kap%d0: continue
                    y,rem=divmod(d*ell*A+ell*tau-P*k,d0)
                    assert rem==0
                    for p,a in zip(active,(ai,aj)):
                        D=d*ell*a+ell*tau-d0*y
                        assert D!=0 and D%p==0
                        bad+=1
                for a in (1,d):
                    assert set(t*m%a for t in range(a))==set(range(a))
                    ie+=1
bounds={}
count=0
sets=[(".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
      (".2899",".2903"),("0",".0054"),("0",".00275"),("0",".0230"),
      ("0",".0006"),("0","1")]
for sig,z,q,beta,b,g,h,lam,kcase in product(*(map(F,t) for t in sets)):
    count+=1
    k=(sig/2,z+q+sig-1)[int(kcase)]
    W=z-g; M=b+sig+W-h-beta; J=sig-k-lam
    Ll=3*sig+b-beta-J-h
    B=-b-2*g+3*sig/2-k/2-beta+2*lam
    vals={"minus_gap":2*W-2*sig,"minus_MhalfW":W/2-M,"minus_ellW":W-Ll,
          "j0_center_d":B-W/2,"j0_center_M":B-(W+M)/4,"j0_mean":B-W/2,
          "j1_center":B-W/8-J/2,"j1_k0":B-(W+J)/2,"j1_mean":B-(M+J)/2}
    for a,v in vals.items(): bounds[a]=max(bounds.get(a,-100),v)
exp={"minus_gap":"-.01968","minus_MhalfW":"-.13019","minus_ellW":"-.146375",
     "j0_center_d":"-.05844375","j0_center_M":"-.055265","j0_mean":"-.05844375",
     "j1_center":"-.02445875","j1_k0":"-.13319","j1_mean":"-.1268325"}
assert all(bounds[k]==F(v) for k,v in exp.items())
assert all(bounds[k]<F("-.0054") for k in bounds if k.startswith("j"))
print(f"{means} exact Q means, {centers} centered and pair-period identities, {freq} inverse-row frequencies")
print(f"{poisson} signed principal/k-Poisson scalars, {carriers} CRT phases, {bad} nonzero actual divisors, {ie} IE bijections")
print(count,"exact corners", {k:str(v) for k,v in bounds.items()})
