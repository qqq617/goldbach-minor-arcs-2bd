#!/usr/bin/env python3
"""Four-slot equality partitions and exact true Type I margins."""
from fractions import Fraction as F
from itertools import product
from math import prod,sqrt

def parts(n):
    if n==0:
        yield ()
    else:
        for p in parts(n-1):
            for i in range(max(p,default=-1)+2):
                yield p+(i,)
def graph_check():
    A=((1+2j,2-1j),(-3+1j,2+4j))
    row=tuple(sum(r) for r in A)
    col=tuple(sum(A[i][k] for i in range(2)) for k in range(2))
    T=sum(row)
    norms=(abs(T),sqrt(sum(abs(x)**2 for x in row)),
                  sqrt(sum(abs(x)**2 for x in col)),
                  sqrt(sum(abs(x)**2 for r in A for x in r)))
    nt=0
    for U,Q in product(parts(4),repeat=2):
        if len(set(U))==len(set(Q))==4: continue
        factor=[int(U.count(i)>1)+2*int(Q.count(j)>1) for i,j in zip(U,Q)]
        assert factor.count(0)<=2
        for signs in ((0,0,1,1),(0,1,0,1),(0,1,1,0)):
            out=0j
            for us in product(range(2),repeat=max(U)+1):
                for qs in product(range(2),repeat=max(Q)+1):
                    z=[A[us[i]][qs[j]] for i,j in zip(U,Q)]
                    out+=prod(v.conjugate() if c else v for v,c in zip(z,signs))
            assert abs(out)<=prod(norms[i] for i in factor)+1e-8
            nt+=1
    return nt

def powers():
    same_U=same_both=Lcomp=F(-1)
    for q,n,p,w in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                           map(F,(".262265",".26306")),map(F,("0",".00155"))):
        sigma,f,h=q-p,n-p,2*q+n-p-1
        M=F(".110")
        Lu=max(0,2*h-sigma-w,h-p-w,sigma-p-h)
        LQ=max(0,n+w-p-sigma+M,n+2*h+2*w-p-2*sigma+2*M,
                  sigma+h+2*w-n-p,3*h+3*w-n-p+M,
                  n+h+w-p-2*sigma+M,n+3*h+w-p-2*sigma+M)
        Lcomp=max(Lcomp,max(Lu,LQ)-f)
        base=h-(sigma+f)/2-2*w
        same_U=max(same_U,base+(f+Lu)/4)
        same_both=max(same_both,base+(f+max(Lu,LQ))/4)
    assert Lcomp<0 and same_U<0 and same_both<0
    return same_U,same_both,Lcomp
if __name__=="__main__":
    print("Checked four-slot equality graphs/sign patterns:",graph_check())
    print("U-only, full graph, pair-norm vs full floor corners:",tuple(map(float,powers())))
