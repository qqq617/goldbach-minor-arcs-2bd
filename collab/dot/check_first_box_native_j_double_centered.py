#!/usr/bin/env python3
"""Arithmetic/corner audit for two-axis native J centering; no analytic estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def p_axis(A, u, r, which):
    if which=="u":
        return [[A[i][j]-sum((A[k][j] for k in range(u)),F(0))/u
                 for j in range(r)] for i in range(u)]
    return [[A[i][j]-sum(A[i], F(0))/r for j in range(r)] for i in range(u)]


def phase_hist(A,u,r,ju,jr,ku,kr):
    # Two Kloosterman row factors evaluated as exact phase histogram mod ur.
    P=Counter()
    for l,g,x,y in product(range(u),range(r),range(1,u),range(1,r)):
        a=(l*pow(x,-1,u)+ju*x)%u
        b=(g*pow(y,-1,r)+jr*y)%r
        P[(a*r*kr+b*u*ku)%(u*r)]+=A[l][g]
    return P


def reduce_hist(P,u,r):
    # e_(ur)(j) expressed as e_u(j/r) e_r(j/u); remove constant rows/cols.
    split={(i,j):P[(i*r+j*u)%(u*r)] for i in range(u) for j in range(r)}
    return tuple(split[i,j]-split[i,0]-split[0,j]+split[0,0]
                 for i in range(1,u) for j in range(1,r))


np=ni=0
for u,r in ((3,5),(5,7),(7,11),(7,13)):
    ku,kr=pow(u,-1,r),pow(r,-1,u)
    # Scaled arbitrary test arrays, including nonzero (0,0) raw mass.
    for seed in (1,2,5):
        A=[[F((seed*i*j+7*i+3*j+seed)%11-5) for j in range(r)] for i in range(u)]
        B=p_axis(p_axis(A,u,r,"u"),u,r,"r")
        assert B==p_axis(p_axis(A,u,r,"r"),u,r,"u")
        assert all(sum(row)==0 for row in B)
        assert all(sum(B[i][j] for i in range(u))==0 for j in range(r))
        assert sum(x*x for row in B for x in row)<=sum(x*x for row in A for x in row)
        for ju,jr in ((0,0),(0,1),(1,0),(2,3)):
            P=phase_hist(A,u,r,ju,jr,ku,kr)
            Q=phase_hist(B,u,r,ju,jr,ku,kr)
            assert reduce_hist(P,u,r)==reduce_hist(Q,u,r)
            np+=1
        test=[[(seed*i+j*j+4*i*j)%13-6 for j in range(r)] for i in range(u)]
        regs=[0]*5
        for l,g,L,G in product(range(u),range(r),range(u),range(r)):
            x=B[l][g]*B[L][G]*test[l][g]*test[L][G]
            regs[0]+=x
            regs[1]+=x*(l==L)
            regs[2]+=x*(g==G)
            regs[3]+=x*(l==L and g==G)
            regs[4]+=x*(l!=L and g!=G)
        assert regs[0]==regs[1]+regs[2]-regs[3]+regs[4]
        ni+=1

ceil={}
corners=0
for n,r,ell,b,a,q in product(*[tuple(map(F,s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    ss=r+b; p=b-a; v=ss-p; h=n+ss+q-1; f=n-ell
    c=n+r; j=c-ell; d=3*v+h-b
    raw=h+(p-ss-b)/2
    Ebase=3*c+p+2*v+2*h
    # u-axis E values: one r Parseval, number of u or divisor peak,
    # and square of the two p-Cauchy counts.
    Eu=r+n+2*p+max(2*r,d)+2*v+2*h
    Eun=r+2*n+2*p+max(2*r,d-n)+2*v+2*h
    a_u=f-n+Eu-Ebase
    a_un=f-n+Eun-Ebase
    assert a_u==f+p+max(2*r,d)-3*n-2*r
    assert a_un==f+p+max(2*r,d-n)-2*n-2*r
    # Only raw zero modes, if needed, have support (0,0) before projection.
    uzero=n+c+j+2*p+2*b+2*v+2*h-Ebase
    both_raw=c+j+c+2*p+2*b+2*v+2*h-Ebase
    both_non=c+j+c+p+2*v+2*h-Ebase
    assert uzero==p+2*b-r-ell
    assert both_raw==p+2*b-ell and both_non==-ell
    ds=dict(u_axis=a_u,u_axis_non=a_un,r_center=p+2*b-ell,
       left_np_flat=-ell,left_np_shape=d-n-2*r-ell,
       left_princ=2*b+2*h-n-ell-p,
       left_zero_non=p+max(2*r,d-n)-n-2*r-ell,
       left_raw=uzero,both_raw=both_raw,both_non=both_non)
    vals={**ds,**{k+"_W":raw+x/2 for k,x in ds.items()}}
    for k,x in vals.items():ceil[k]=max(x,ceil.get(k,-1))
    corners+=1
assert ceil["r_center_W"]==F("-.002265")
assert max(v for k,v in ceil.items() if k.endswith("_W"))<0
print("exact two-center phase identities",np,"intersection IE",ni)
print("rational corners",corners,{k:str(v) for k,v in ceil.items()})
