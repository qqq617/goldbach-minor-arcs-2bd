"""Full projection at kt, exact CRT and shifted Fourier phases in 440."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd,lcm

from check_434 import project,units


U0=tuple(p*q for p in (11,13,17) for q in (19,23,29))
U1=tuple(p*q for p in (5,11,13) for q in (19,23))


@lru_cache(None)
def residual(k,Z,U):
    return {x:sum(u%k==x for u in U)-c for x,c in project(k,Z,U).items()}


def finite():
    periods=composite=ramified=singular=truth=phases=cases=lift=0
    for U,Z in ((U0,9),(U1,5)):
        for k,t,v in product(range(2,11),(1,2,3,4,6,9,12),(2,4,6,8,9,18)):
            r=gcd(t,v)
            L=k*lcm(t,v)
            B1=residual(k*t,Z,U)
            B2=residual(k*v,Z,U)
            B0=residual(k*r,Z,U)
            for B in (B1,B2):
                sums=defaultdict(int)
                for x,w in B.items():
                    sums[x%(k*r)]+=w
                assert sums==B0
                lift+=1
            for A in (7,35,49,175):
                assert gcd(A,t*v)==1
                idx=[]
                for y,B in ((t,B1),(v,B2)):
                    f={}
                    for x,b in B.items():
                        m=A*pow(x,-1,k*y)%(k*y)
                        for m0 in range(m,L,k*y):
                            key=(m0,x%k)
                            assert key not in f
                            f[key]=(x,b)
                    idx.append(f)
                ztab={}
                for z in units(L):
                    key=(A*pow(z,-1,L)%L,z%k)
                    assert key not in ztab
                    ztab[key]=z
                keys=set(idx[0]).intersection(idx[1])
                assert keys==set(ztab)
                sq=0
                for key in keys:
                    x,b1=idx[0][key]
                    y,b2=idx[1][key]
                    z=ztab[key]
                    assert z%(k*t)==x and z%(k*v)==y and (x-y)%(k*r)==0
                    sq+=b1*b2
                    truth+=1
                assert sq==sum(x*x for x in B0.values())
                periods+=1
                composite+=int(r>1)
                ramified+=int(gcd(k,t*v)>1)
                singular+=int(gcd(k,A)>1)
    for k,t,d,q,u in product(range(2,21),(1,2,3,4,6,9),(1,2,5),(1,2,4,7,9),(11,13,17)):
        K=k*t
        M=u*d
        if gcd(q*K,M)!=1:
            continue
        for r,j in product(range(q),(-13,-1,0,1,11)):
            z=q*j-K*r
            h=Q(j*pow(M,-1,K),K)
            h0=Q(z,q*M*K)+Q(r,q*M)-Q(z*pow(q*K,-1,M)+r*pow(q,-1,M),M)
            assert (h-h0).denominator==1
            phases+=1
        cases+=1
    print('periods',periods,'nontrivial gcd',composite,'shared factors',ramified)
    print('singular',singular,'rows',truth,'lifts',lift,'phases',phases,'families',cases)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(440,'TotalProjection')
