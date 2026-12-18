#!/usr/bin/env python3
"""Exact line transform, signed packet overlap and rational scale corners."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))
                     for j in range(2)) for i in range(2))
def vv(A,v): return tuple(sum(A[i][k]*v[k] for k in range(2)) for i in range(2))
def detv(u,v):return u[0]*v[1]-u[1]*v[0]
W=((0,1),(-1,0)); e2=(0,1); e1=(1,0)
N=E=0
for r,p,t1,t2 in ((5,7,11,13),(11,13,17,19)):
    for d,k,z,j,c,dd,l in product((1,2,3),(-2,1,2),(-4,-1,1,4),
                                   (-3,0,2,7),(-2,1,3,5),(-2,1,3),(1,2,4)):
        M=((j,c*d),(dd,l*d)); Md=((j,c),(dd,l))
        A=d*(j*l-c*dd)
        if A==0 or gcd(A,r*p*t1*t2)!=1 or gcd(z,r*p)!=1:continue
        cc=c*d;ll=l*d; V=cc+k*ll; U=j*z-cc; Ff=z*(j+k*dd)-V
        assert cc*Ff==U*V-z*k*A
        for prime,v,u,carrier in ((t1,e2,e2,cc),(t2,e2,(-k,1),V),
                                  (r,(z,-1),e2,U),(p,(z,-1),(-k,1),Ff)):
            assert (detv(vv(M,v),u)%prime==0)==(carrier%prime==0)
            vd = e1 if v==e2 else (d,z)
            ud = (1,0) if u==e2 else (1,k)
            assert (detv(vv(mm(mm(W,Md),W),vd),ud)%prime==0)==(carrier%prime==0)
        if all((N0%p0)==0 for N0,p0 in ((cc,t1),(V,t2),(U,r),(Ff,p))):
            assert cc%r and cc%t2 and V%p
        N+=1
    flags=(r,p,t1,t2)
    for I in combinations(flags,3):
        fixed=set(I)&{t1,t2}
        moving=set(I)&{r,p}
        assert fixed and moving
        for d,z,z2,c in product((1,2,3),range(-8,9),range(-8,9),range(-8,9)):
            if all(detv(vv(((1,0),(c,1)),(1,0) if q in fixed else (d,z2)),
                    (1,0) if q in fixed else (d,z))%q==0 for q in I):
                assert all(c%q==0 for q in fixed)
                assert all((z-z2-d*c)%q==0 for q in moving)
                E+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
T=F(7,64)+64*F(".000050")-F(1,2)
ans=[max(T+(s+g)/2 for s,g in product(S,G)),
     max(T+s for s in S),max(T+2*s for s in S),max(T+F(5,2)*s for s in S)]
assert ans==list(map(F,("-.2994725","-.2397700","-.0921150","-.0182875")))
print("exact prime flags",N,"cross-z overlaps",E,"active-size margins",ans)
