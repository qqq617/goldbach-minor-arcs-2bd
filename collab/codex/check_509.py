"""Moving prefixes, complex covariance and a discrete majorant."""
from cmath import exp
from math import prod, log, isclose, sqrt
from random import Random
from check_508 import powerset


def covariance():
    ps=(3,5,7,11,13,17,19,23)
    sets=[set(s) for s in powerset(ps)]
    rng=Random(509)
    nc=ne=nm=0
    for _ in range(24):
        active={p:rng.choice([0,.25,1.,1.655,3.31,5.]) for p in ps}
        w={p:g/(p-2+g) if p<=13 else 1/p for p,g in active.items()}
        law=[prod(w[p] if p in S else 1-w[p] for p in ps) for S in sets]
        assert isclose(sum(law),1.)
        for t,s in [(0,0),(0,1.5),(.01,.01),(-.3102,-.3101),
                    (1.251,-.4),(rng.random()*70,rng.random()*40)]:
            a={p:exp(-1j*t*log(p)) for p in ps}
            b={p:exp(1j*s*log(p)) for p in ps}
            direct=sum(v*prod((1-a[p])*(1-b[p]) for p in S)
                       for v,S in zip(law,sets))
            euler=prod(1+w[p]*(a[p]*b[p]-a[p]-b[p]) for p in ps)
            assert abs(euler-direct)<1e-10
            nc+=1
        for D in (3,7,15,33,112,345):
            delta=.07
            edge=[T for T in sets if abs(log(prod(T)/D))<=delta]
            upper=sum(prod(4*w[p] if p in T else 1+3*w[p] for p in ps)
                      for T in edge)
            exact=bound=0.
            cutoff=[T for T in sets if prod(T)<=D]
            for v,S in zip(law,sets):
                bound+=v*4**len(S)*sum(T<=S for T in edge)
                exact+=v*sum((-1)**len(T) for T in cutoff if T<=S)**2
            gram=sum((-1)**(len(T)+len(R))*prod(w[p] for p in T|R)
                     for T in cutoff for R in cutoff)
            assert abs(upper-bound)<1e-9 and abs(exact-gram)<1e-10
            ne+=len(edge)
            nm+=1
    print('covariances, edge terms, moving squares',nc,ne,nm)


def kernel():
    count=shifts=pairs=0
    for X in [2,3,7,12,20,50,100]:
        for lo,hi in [(1,1),(1,3.31),(1.655,1),(1.655,2),(3,4)]:
            def R(a):
                v=max(1.,X/(1+abs(a)))
                return min(v,sqrt(X))**lo*max(1,v/sqrt(X))**hi
            N=2*X
            f={j:1/((1+abs(j))*R(j)) for j in range(-N,N+1)}
            s2=sum(x*x for x in f.values())
            assert s2<=5/X and max(f.values())<=1/X+1e-12
            dsum=sum(R(a-b)*x*y for a,x in f.items() for b,y in f.items())
            upper=sum(f.values())**2
            for k in range(-X,X+1):
                corr=sum(x*f.get(j+k,0.) for j,x in f.items())
                assert corr<=s2+1e-12 and R(k)<=R(0)/(1+abs(k))+1+1e-10
                upper+=s2*R(0)/(1+abs(k))
                shifts+=1
            assert dsum<=upper+1e-9
            count+=1
            pairs+=len(f)**2
    print('kernels, shifts, pairs',count,shifts,pairs)


def finite():
    covariance()
    kernel()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(509,'FourierCovarianceAtMovingCuts')
