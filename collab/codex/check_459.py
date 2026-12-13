"""Prime choices and residue weights after switching the modulus, note 459."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def finite():
    choices=multi=high=poles=0
    for p,r,w,d in ((5,7,1,2),(7,11,2,1),(11,13,1,3)):
        s=p*r*w
        for ell in range(1,420):
            if ell%(p*r)==0:
                multi+=1
                continue
            chosen=p if ell%p else r
            high+=int(chosen==r)
            assert s%chosen==0 and ell%chosen
            P=s*d*ell
            for C in divisors_small(P):
                D=P//C
                b=prod(t for t in (p,r,2) if s%t==0 and C%(t*t)==0)
                assert ell%b==0 and (s//chosen)%b==0
                assert b%p or b%r
                if C==b*b and b>1:
                    poles+=1
                    assert D*(b*b)==P
                choices+=1
    print('levels',choices,'second choice',high,'double',multi,'potential poles',poles)
    assert min(multi,high,poles)>0
    scale=0
    for N in (4,8,12,20):
        S=N*N
        for b in (N,2*N):
            for X,Y,V,Z,U in product((1,N,S),(S,S*N,S*S),(1,3),(1,5),(1,3)):
                W=S
                O=Q(V*V,Z)
                L=Q(X*Y,S*S)
                P=Q(X*Y,S*Z)
                D=P/(b*b)
                assert Q(X,U)<=b*b
                assert Q(Y,b)/D/(V**2)==Q(b*W,X)/O
                assert L/b*(Q(b*W,X))==Q(Y,S)
                scale+=1
    print('pole scales',scale)
    actual=0
    for N in (6,10,24):
        S=N*N
        for R in range(1,N+1):
            for v in range(1,S//R+1):
                for G in (1,R):
                    T=S*R*v
                    assert Q(1+T//S,v*N)<=Q(1,N)+Q(R,N)
                    assert Q(G,v)*(1+Q(T*R,S**2))==Q(G,v)+Q(G*R**2,S)
                    actual+=1
    print('restricted short column',actual)


def divisors_small(P):
    values=[1]
    v=2
    while v*v<=P:
        if P%v==0:
            u=len(values)
            while P%v==0:
                P//=v
                values.extend([v*d for d in values[-u:]])
        v+=1
    if P>1:
        values.extend([P*d for d in values])
    return values


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(459,'PoleFirstColumn')
