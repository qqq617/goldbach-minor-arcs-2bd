#!/usr/bin/env python3
"""Exact phase/injection/overlap and rational corner tests for native J marked p."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

phase_count=inject_count=ray_count=ie_count=0
ps=(2,3,5,7,11)
for u,r in ((47,59),(71,79),(101,109)):
    c=u*r
    Jt=c//(3*max(ps))
    seen=set()
    for p,nu in product(ps,range(-Jt,Jt+1)):
        if nu%p==0:
            continue
        n=nu*pow(p,-1,c)%c
        assert n not in seen
        seen.add(n)
        inject_count+=1
    for p,pp,g,gp in product(ps,ps,range(1,4),range(1,4)):
        assert max(p*gp,pp*g)<r
        assert (p*pow(g,-1,r)%r==pp*pow(gp,-1,r)%r)==(p*gp==pp*g)
        if p!=pp and p*gp==pp*g:
            assert g%p==0 and gp%pp==0 and g//p==gp//pp
        ray_count+=1

for q,p in ((5,2),(7,3),(11,5),(13,7),(17,11),(19,2)):
    for m,nu in product(range(q),repeat=2):
        pinv=pow(p,-1,q)
        a=Counter((m*pinv*pow(x,-1,q)-nu*x)%q for x in range(1,q))
        b=Counter((m*pow(y,-1,q)-nu*pinv*y)%q for y in range(1,q))
        assert a==b
        phase_count+=1

for u,r in ((7,11),(11,13),(13,17)):
    for nu in (1,6,10,14,15,21,30,37):
        rows=[]
        for p,k in product(ps[:3],range(1,11)):
            if nu%p!=0:
                rows.append((p,k*pow(p,-1,u)%u,k*pow(p,-1,r)%r,(p+k+nu)%9-4))
        bins=[0]*8
        for (p,l,g,x),(pp,ll,gg,y) in product(rows,repeat=2):
            state=(p==pp)+2*(l==ll)+4*(g==gg)
            for j in range(8):
                if state&j==j:
                    bins[j]+=x*y
        assert sum((-1)**j.bit_count()*bins[j] for j in range(8))==sum(
          x*y for (p,l,g,x),(pp,ll,gg,y) in product(rows,repeat=2)
          if p!=pp and l!=ll and g!=gg)
        ie_count+=1

ceil={}
corners=0
for n,r,ell,b,a,q in product(*[tuple(map(F,s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    ss=r+b
    p=b-a
    v=ss-p
    h=n+ss+q-1
    f=n-ell
    c=n+r
    j=c-ell
    d=3*v+h-b
    raw=h+(p-ss-b)/2
    assert j-p>n and p+j<c and f+p<r and d<2*c
    es=dict(p_linear=max(-f,-p), p_diag=-p, p_diag_raw=j+2*b-2*c,
        p_r=2*b-ell,p_u=max(2*r,d-n)-2*r-ell,p_u_raw=2*b-r-ell,
        p_ur=-ell,p_ur_raw=2*b-ell)
    vals=dict(f_over_r=f-p, J_over_R_over_N=j-p-n)
    vals.update(es)
    vals.update({k+"_W":raw+x/2 for k,x in es.items()})
    for k,x in vals.items():
        ceil[k]=max(x,ceil.get(k,-1))
    corners+=1
assert max(v for k,v in ceil.items() if k.endswith("_W"))<0
print("phase permutations",phase_count,"ratio injections",inject_count,
      "p/g equality checks",ray_count,"three-event union IE",ie_count)
print("rational corners",corners,{k:str(v) for k,v in ceil.items()})
