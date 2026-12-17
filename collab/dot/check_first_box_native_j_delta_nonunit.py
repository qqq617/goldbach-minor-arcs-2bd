#!/usr/bin/env python3
"""Integer and endpoint checks for the ν-axis / δ-nonunit transfer."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def ramprime(x,p):
    return p-1 if x%p==0 else -1


def rprod(x,p,pp):
    return ramprime(x,p)*ramprime(x,pp)


ncrt=0
for u,r,p,pp in ((5,7,2,3),(7,11,2,5),(11,13,3,5)):
    c=u*r
    P=p*pp
    ip=pow(P,-1,c)
    for s in range(-c//2,c//2):
        for d in (-2*c,-c,0,c,2*c,3*c+1):
            ell=s+d
            coeff=ell-P*s*ip
            residues=Counter((nu*coeff)%(P*c) for nu in range(P*c) if gcd(nu,P)==1)
            if coeff%c:
                # ∑_{h mod c} e_c(h·coeff)=0 in every fixed unit class mod P.
                for a in range(P):
                    if gcd(a,P)==1:
                        hist=Counter((h*coeff)%c for h in range(c))
                        assert len(set(hist.values()))==1 and len(hist)>1
                want=0
            else:
                # After the absolutely exact h sum, use order-P cyclotomic CRT.
                want=c*rprod(coeff//c,p,pp)
                assert want==c*rprod(ell,p,pp)
            assert (ell%c==s%c) or want==0
            assert sum(residues.values())==c*(p-1)*(pp-1)
            ncrt+=1

ncontract=nram=nIE=0
for q,qq in ((5,7),(7,11),(11,13)):
    for h in range(1,q):
        hist=Counter(h*pow(x,-1,q)%q for x in range(1,q))
        assert hist==Counter(range(1,q)) # additive value −1
        nram+=1
    for seed in (1,2,3):
        parts=[]
        for p in (2,3,5)[:2]:
            A=[[F((seed*i*j+7*i+p*j+seed)%13-6) for j in range(qq)] for i in range(q)]
            B=[[A[i][j]-sum(A[i])/qq-sum(A[k][j] for k in range(q))/q
                    +sum(map(sum,A))/(q*qq) for j in range(qq)] for i in range(q)]
            parts.append(B)
            assert all(sum(B[i][j] for i in range(q))==0 for j in range(qq))
            assert all(sum(B[i])==0 for i in range(q))
            for j in range(qq):
                assert sum((q*(i==0)-1)*B[i][j] for i in range(q))==q*B[0][j]
        B,D=parts
        for j,jj in product(range(qq),repeat=2):
            assert -sum(B[i][j]*D[ii][jj] for i,ii in product(range(q),repeat=2)
                        if i!=ii)==sum(B[i][j]*D[i][jj] for i in range(q))
            ncontract+=1
        rows=[(p,i,j,M[i][j]*(q*(i==0)-1)*(2*j+1))
              for p,M in zip((2,3),parts) for i in range(q) for j in range(qq)]
        bins=[0]*8
        residual=0
        for (p,i,j,x),(pp,ii,jj,y) in product(rows,repeat=2):
            state=(p==pp)+2*(i==ii)+4*(j==jj)
            if not state:
                residual+=x*y
            for bit in range(8):
                if state&bit==bit:
                    bins[bit]+=x*y
        assert residual==sum((-1)**b.bit_count()*bins[b] for b in range(8))
        nIE+=1

ceil={}
corners=0
for n,r,ell,b,a,q in product(*[tuple(map(F,x.split())) for x in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    ss=r+b;p=b-a;v=ss-p;h=n+ss+q-1;c=n+r;j=c-ell;d=3*v+h-b
    raw=h+(p-ss-b)/2
    for q1,q2 in ((n,r),(r,n)):
        assert j>q1 and j-q1<q2
        es=dict(axis_non=max(p-q1,p+d-2*c,p-2*q1),
            axis_raw=p+2*b-q2-ell,
            delta_axis=p+2*b-2*q1,
            delta_zero=p+2*b-c-ell,delta_other_full=p+2*b-2*c)
        vals={**es,**{k+"_W":raw+s/2 for k,s in es.items()}}
        for k,x in vals.items():
            ceil[k]=max(x,ceil.get(k,-1))
    corners+=1
assert max(x for k,x in ceil.items() if k.endswith("_W"))<0
print("periodic CRT checks",ncrt,"q Ramanujan",nram,"q contractions",ncontract,
      "axis group IE",nIE)
print("rational corners",corners,{k:str(v) for k,v in ceil.items()})
