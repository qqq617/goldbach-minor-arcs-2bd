"""Check the smooth finite difference and its spectral factor at arbitrary rows."""
from check_508 import powerset
from cmath import exp
from math import prod,log
from random import Random


def phi(t):
    return (1-t*t)**6 if abs(t)<1 else 0


def finite():
    ps=(3,5,7,11,13,17,19,23)
    rng=Random(512)
    n=four=tuples=0
    for S in powerset(ps):
        if not S:
            continue
        P=prod(S)
        c=P*prod(p for p in S if rng.randrange(2)==0)
        b=rng.choice([29,31,37])
        L0=log(2*b*c)
        for mult in (1.,5.,12.):
            a=rng.random()
            B=sum((-1)**len(d)*phi(mult*(log(b*prod(d))/L0-a))
                  for d in powerset(S))
            for p in S:
                T=set(S)-{p}
                alt=sum((-1)**len(d)*(phi(mult*(log(b*prod(d))/L0-a))-
                                      phi(mult*(log(p*b*prod(d))/L0-a)))
                        for d in powerset(T))
                assert abs(alt-B)<1e-11
                n+=1
        for t in (0.,.01,-.15,3.,7.,250.,rng.random()*40):
            g={p:abs(1-exp(-1j*t*log(p)/L0)) for p in S}
            assert all(g[p]<=min(2.,abs(t)*log(p)/L0)+1e-12 for p in S)
            direct=sum((-1)**len(d)*exp(-1j*t*log(prod(d))/L0) for d in powerset(S))
            assert abs(abs(direct)-prod(g.values()))<1e-10
            four+=1
            for k in (1,2,3):
                bins=[tuple(p for p in S if log(p)/L0<1/(4+i)) for i in range(k)]
                if min(map(len,bins))==0:
                    continue
                cost=sum(prod(g[p]/(p-2) for p in Q)
                         for Q in powerset(S) if len(Q)==k and all(p in bins[i] for i,p in enumerate(Q)))
                assert cost<=prod(sum(g[p]/(p-2) for p in T) for T in bins)+1e-12
                tuples+=1
    print('finite differences, spectral products, subset bounds',n,four,tuples)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(512,'SmoothDivisorProducts')
