#!/usr/bin/env python3
"""Finite ANOVA, fixed determinant fibers, marked exact graph, and margins."""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod


def anova():
    dims=(4,6,8)
    xs=list(product(*(range(d) for d in dims)))
    def avg(f,axis):
        out={}
        for x in xs:
            out[x]=sum(f[x[:axis]+(i,)+x[axis+1:]] for i in range(dims[axis]))/dims[axis]
        return out
    cases=0
    for trial in range(1,4):
        F={x:Fraction(((x[0]+2*x[1]+x[2]+trial)**2)%11,7) for x in xs}
        G=[]
        for flags in product((0,1),repeat=3):
            g=F.copy()
            for i,flag in enumerate(flags):
                ag=avg(g,i)
                g={x:g[x]-ag[x] for x in xs} if flag else ag
            for i,flag in enumerate(flags):
                ag=avg(g,i)
                assert all(ag[x]==(0 if flag else g[x]) for x in xs)
            G.append(g)
            cases+=len(xs)
        assert all(sum(g[x] for g in G)==F[x] for x in xs)
        assert sum(sum(y*y for y in g.values()) for g in G)==sum(y*y for y in F.values())
    return cases


def determinant_fibers():
    num=0
    for q,k in ((101,2),(137,9),(199,5),(173,-70),(103,42)):
        assert gcd(q,k)==1
        for delta in range(-90,91):
            fibers=[]
            for qp in range(95,300):
                kp0=delta+k*qp
                if kp0%q==0 and gcd(qp,kp0//q)==1:
                    fibers.append((qp,kp0//q))
            assert len(fibers)<=1+204//q
            for x,y in zip(fibers,fibers[1:]):
                assert (y[0]-x[0])%q==0
                assert y[1]-x[1]==((y[0]-x[0])//q)*k
            if delta==0:
                assert fibers==[(q,k)]
            num+=1
    return num


def inner_marked():
    Qs={prod(a+b):set(a+b)
        for a in combinations((11,13,17,19),2)
        for b in combinations((3,5,7),2)}
    hits=0
    for Q,s in Qs.items():
        for kap in range(-19,20):
            if gcd(Q,kap)!=1:
                continue
            keys={}
            for Qp,t in Qs.items():
                common=sorted(s&t)
                marked=[prod(choice) for n in range(1,len(common)+1)
                        for choice in combinations(common,n)]
                for b in marked:
                    for j in (-2,-1,0,1,2):
                        D=b*j
                        kp0=D+kap*Qp
                        if kp0%Q==0 and gcd(Qp,kp0//Q)==1:
                            assert D%b==0
                            keys.setdefault((b,j),set()).add((Qp,kp0//Q))
                            hits+=1
            for fibers in keys.values():
                assert len(fibers)<=1+(max(Qs)-min(Qs))//Q
    return hits


def corners():
    rows=[]
    for y,pi,eta,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi+eta
        sig=q-d-j
        h=y+sig+q-1000000
        v=pi-d
        rho=eta-j
        rows.append((sig+h-2*y,2*h-sig,2*sig+h-y,v-(sig-h),sig-h-2*rho))
    assert max(r[0] for r in rows)==-8839
    assert max(r[1] for r in rows)==3989
    assert min(r[2] for r in rows)>0
    assert min(r[3] for r in rows)==109773
    assert min(r[4] for r in rows)==48743
    return len(rows)


if __name__=="__main__":
    print("ANOVA entries, fixed determinant fibers, marked graph hits, corners:",
          anova(),determinant_fibers(),inner_marked(),corners())

