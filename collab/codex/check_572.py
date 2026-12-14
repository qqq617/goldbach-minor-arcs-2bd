"""Check projection energies and the highest common powers with exact integers."""
from itertools import product
from collections import defaultdict
from math import prod
from fractions import Fraction
from check_571 import line_vectors,label,primitive_function


def verify(a,b,m,ids):
    levels=[(i,j) for i in range(a+1) for j in range(b+1)]
    q=lambda u:2**u[0]*3**u[1]
    rays=list(product(line_vectors(2,a),line_vectors(3,b)))
    norm=len(rays)
    P={u:[(label(2,u[0],*v),label(3,u[1],*w)) for v,w in rays] for u in levels}
    J={u:len(set(P[u])) for u in levels}
    f={}
    for u in ids:
        r,s=u
        def entry(x,y,k):
            v=primitive_function(2,r,k)[x] if r else 1
            w=primitive_function(3,s,k)[y] if s else 1
            return v*w
        f[u]=[entry(x,y,3)+entry(x,y,5) for x,y in P[u]]
    E={u:Fraction(sum(v*v for v in t),norm) for u,t in f.items()}
    def projections(t):
        avg={}
        out={}
        for u in levels:
            A=defaultdict(int)
            for c,v in zip(P[u],t):
                A[c]+=v
            avg[u]=[A[c]*J[u] for c in P[u]]
            i,j=u
            out[u]=[sum((-1)**(r+s)*avg[i-r,j-s][k] for r in range(min(i,1)+1)
                        for s in range(min(j,1)+1)) for k in range(norm)]
        assert [sum(x) for x in zip(*out.values())]==[norm*y for y in t]
        return out
    rows={I:[prod(f[u][k] for u in I) for k in range(norm)] for I in product(ids,repeat=m)}
    n=z=0
    for I,X in rows.items():
        coeff=projections(X)
        for H,Y in rows.items():
            both=I+H
            L=tuple(map(max,zip(*both)))
            unique=any(L[r]>0 and sum(u[r]==L[r] for u in both)==1 for r in (0,1))
            rhs=prod(E[v]*J[v] for v in both)/J[L]**2
            for u,T in coeff.items():
                U=sum(x*y for x,y in zip(T,Y))
                if unique or q(L)%q(u):
                    assert U==0
                    z+=1
                assert Fraction(U,norm**2)**2<=4**sum(x>0 for x in u)*rhs
                n+=1
    return n,z


def finite():
    X=verify(2,2,2,[(1,0),(2,0),(0,1),(0,2),(1,1),(2,1),(2,2)])
    Y=verify(2,1,3,[(1,0),(2,0),(0,1),(1,1)])
    print('pairings, forced zeros',X[0]+Y[0],X[1]+Y[1])


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(572,'ProjectiveMomentsFromLocalProjections')
