#!/usr/bin/env python3
"""Finite unit-shift omission identities and exact endpoint checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def cyclocst(C,q,n):
    return all(C[j] == C[1] for j in range(1,q)) and C[0]-C[1]==n


nt=nd=nrow=nbranch=0
for q in (5,7,11,13,17,19):
    for t in range(1,q):
        ti=pow(t,-1,q)
        diag=Counter()
        for a,b in product(range(q),repeat=2):
            C=Counter((a*pow(x,-1,q)-b*pow((x+t)%q,-1,q))%q
                      for x in range(1,q) if (x+t)%q)
            K=Counter(((a*pow(z,-1,q)+b*z-a-b)*ti)%q for z in range(1,q))
            K[0]-=1
            assert C==K
            if a==b:
                diag.update(C)
            if a==0:
                expected=Counter({0:-1,(-b*ti)%q:-1}) if b else Counter({0:q-2})
                C.subtract(expected)
                assert cyclocst(C,q,0)
                nrow+=1
            nt+=1
        assert cyclocst(diag,q,0)
        for a in range(q):
            actual=Counter()
            for b in range(q):
                for x in range(1,q):
                    if (x+t)%q:
                        actual[(a*pow(x,-1,q)-b*pow((x+t)%q,-1,q))%q]+=q*(b==0)-1
            direct=Counter(a*pow(x,-1,q)%q
                           for x in range(1,q) if (x+t)%q)
            assert all(actual[j]==q*direct[j]-(q-2) for j in range(q))
            nd+=1

for p,pp in ((3,5),(5,7),(7,11)):
    P=p*pp
    for nu in range(P):
        if nu%p==0 or nu%pp==0:
            continue
        total=0
        for d,sign in ((1,1),(p,-1),(pp,-1),(P,1)):
            cPd=(p-1 if d%p==0 else -1)*(pp-1 if d%pp==0 else -1)
            assert cPd*sign>0
            total+=F(cPd*sign,P)
            nbranch+=1
        assert total==1

ceil={}
corners=0
for n,r,ell,b,a,q in product(*[tuple(map(F,s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    ss=r+b; p=b-a; h=n+ss+q-1; c=n+r
    raw=h+(p-ss-b)/2
    ex=dict(raw_raw=2*b+p-c, raw_non=b+p-c/2,
       short=-F(".0083"), one_omission=p-min(n,r),
       two_omissions=p-c, zero_row=p-min(n,r)/2,
       graph_u=p+F(".058")-n/2, graph_r=p+F(".077")-r/2)
    vals={**ex,**{k+"_W":raw+s/2 for k,s in ex.items()}}
    for k,x in vals.items():ceil[k]=max(x,ceil.get(k,-1))
    corners+=1

assert ceil["short_W"]==F("-.0002575")
assert max(x for k,x in ceil.items() if k.endswith("_W"))<0
print("exact omission",nt,"zero rows",nrow,
      "raw vertex contractions",nd,"complete divisor branch weights",nbranch)
print("rational corners",corners,{k:str(v) for k,v in ceil.items()})
