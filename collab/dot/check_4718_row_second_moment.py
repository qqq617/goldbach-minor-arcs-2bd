#!/usr/bin/env python3
"""Check 47.18 row second-moment projections and overlap bookkeeping."""
import cmath
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, pi


def ep(n,q):
    return cmath.exp(2j*pi*(n%q)/q)


def close(a,b):
    assert abs(a-b)<1e-7,(a,b)


def check_small_projection():
    n=0
    for u,v,p in ((13,19,5),(17,23,7),(19,29,7)):
        c0=u*v
        c=c0*p
        for Q,l,k in product((11,17,31),(1,2,3,4),range(-32,33)):
            if gcd(Q,c)!=1: continue
            for y in (1,2,c0-1):
                if gcd(y,c0)!=1: continue
                got=0
                for z in range(1,p):
                    x=(p*pow(p,-1,c0)*y+c0*pow(c0,-1,p)*z)%c
                    got+=ep(x*k*pow(Q,-1,c),c)/p
                main=ep(y*k*pow(p*Q,-1,c0),c0)
                close(got,main*((k%p==0)-F(1,p)))
                if k%p==0:
                    close(main,ep(y*(k//p)*pow(Q,-1,c0),c0))
                n+=1
    return n


def check_representations():
    n=0
    Ss=[p*v for p,v in product((5,7,11),(31,37,41,43))]
    for s,t in product(Ss,repeat=2):
        if s==t: continue
        d=gcd(s,t)
        for a,b in product(range(-15,16),repeat=2):
            if gcd(a,s)!=1 or gcd(b,t)!=1: continue
            num=(a*t-b*s)//d
            den=s*t//d
            assert num
            assert gcd(num,den) in (1,d)
            if d>=31 and abs(num)<d:
                assert gcd(num,den)==1
            if gcd(num,den)>1:
                assert all(gcd(num,p)==1 for p in (31,37,41,43) if den%p==0 and p!=d)
            n+=1
    return n


def check_group_masks():
    counted=0
    vs=range(3)
    ps=range(4)
    for mask in (0,1,3,19,27,47,90):
        z={(v,p):complex((v+2*p+mask)%7,(2*v+p+mask)%5)
          if ((mask+3*v+p)%5) else 0j for v,p in product(vs,ps)}
        byv={v:sum(z[v,p] for p in ps) for v in vs}
        byp={p:sum(z[v,p] for v in vs) for p in ps}
        T=sum(z.values())
        Bv={v:byv[v]*(T-byv[v]).conjugate()-
                 sum(z[v,p]*(byp[p]-z[v,p]).conjugate() for p in ps)
                 for v in vs}
        Bmat={(v,w):byv[v]*byv[w].conjugate()-
                  sum(z[v,p]*z[w,p].conjugate() for p in ps)
                   for v in vs for w in vs if v!=w}
        terms=[]
        for v,w,p,q in product(vs,vs,ps,ps):
            if v!=w and p!=q:
                terms.append((v,w,z[v,p]*z[w,q].conjugate()))
        direct=[0j,0j,0j,0j]
        double=[0j,0j]
        union=0j
        for (v,w,s),(i,j,t) in product(terms,repeat=2):
            weights=s*t.conjugate()
            flags=[v==i,v==j,w==i,w==j]
            assert sum(flags)<=2
            for k in range(4):
                direct[k]+=weights*flags[k]
            double[0]+=weights*(flags[0] and flags[3])
            double[1]+=weights*(flags[1] and flags[2])
            union+=weights*any(flags)
            counted+=1
        exact=(sum(abs(z)**2 for z in Bv.values()),
               sum(z*z for z in Bv.values()),
               sum(z.conjugate()**2 for z in Bv.values()),
               sum(abs(z)**2 for z in Bv.values()))
        for a,b in zip(direct,exact): close(a,b)
        close(double[0],sum(abs(z)**2 for z in Bmat.values()))
        close(double[1],sum(z*z for z in Bmat.values()))
        close(union,sum(exact)-sum(double))
    return counted


def check_endpoints():
    mx=[-10**9]*6
    n=0
    for y,p,e,d,c in product((266975,267177),(498325,498527),
                            (61649,61851),(211499,215501),(0,1965)):
        q=p+e
        L=d+c
        sig=q-L
        f=y-L
        h=y+sig+q-1000000
        R=e-c
        Q=[-f,-F(f+R,2),F(sig+h-f-2*y,2)]
        for i,x in enumerate(Q+[(2*h-sig)+x for x in Q]):
            mx[i]=max(mx[i],x)
        n+=1
    assert mx==[-49509,F(-109193,2),F(-64315,2),
                -51689,F(-109551,2),F(-56741,2)],mx
    return n,list(map(str,mx))


if __name__=="__main__":
    print("small factor CRT projections:",check_small_projection())
    print("rational-pair gcd identities:",check_representations())
    print("overlap mask products:",check_group_masks())
    print("exact endpoints in millionths:",check_endpoints())

