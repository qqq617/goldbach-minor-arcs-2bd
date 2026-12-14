"""Exact periodic model with nonuniform weights on the primes."""
from fractions import Fraction as Q
from math import prod, gcd
from itertools import combinations, product
from random import Random


def powerset(S):
    for j in range(len(S)+1):
        yield from combinations(S,j)


def period_test():
    ps=(3,5,7,11)
    R=prod(ps)
    count=candidates=terms=0
    rng=Random(508)
    for it in range(40):
        cut=rng.randrange(3,100)
        A=2*(1+R*it)
        b=rng.choice([13,17,19])
        r=rng.choice([23,29])
        u={p:rng.choice([Q(0),Q(1),Q(3,2),Q(4)]) for p in ps}
        active=[p for p in ps if u[p]]
        a0=A*pow(b,-1,r)%r
        V=prod((p-2+u[p])/p for p in ps)
        w={p:u[p]/(p-2+u[p]) for p in active}
        left=Q(0)
        prefixes={tuple(S):sum((-1)**len(d) for d in powerset(S) if prod(d)<=cut)
                  for S in powerset(active)}
        for j in range(R):
            c=a0+r*j
            f=prod(u[p] for p in ps if c%p==0)
            if not f or gcd(A-b*c,R)>1:
                continue
            S=tuple(p for p in active if not c%p)
            left+=f*prefixes[S]**2
            candidates+=1
        right=Q(0)
        for S in powerset(active):
            prob=prod(w[p] if p in S else 1-w[p] for p in active)
            right+=prob*prefixes[S]**2
        divs=[d for d in powerset(active) if prod(d)<=cut]
        gram=sum((-1)**(len(s)+len(t))*prod(w[p] for p in set(s)|set(t))
                 for s,t in product(divs,repeat=2))
        assert left/R==V*right and right==gram
        count+=1
        terms+=len(divs)**2
    print('periods, positive candidates, Gram terms',count,candidates,terms)


def truncate():
    count=0
    for n in range(1,7):
        for values in product([Q(-1),Q(0),Q(3,2)],repeat=n):
            terms=[Q(1)]
            for x in values:
                terms=[a+b*x for a,b in zip(terms+[0],[0]+terms)]
            upper=prod(1+2*abs(x) for x in values)
            full=prod(1+x for x in values)
            for r in range(n+1):
                assert abs(full-sum(terms[:r+1]))*2**r<=upper
                count+=1
    print('truncations',count)


def independent():
    ps=[3,5,7,11,13,17,19]
    count=0
    for H in powerset(ps):
        for i in range(1,17):
            def u(p):
                return Q(i,9) if p in H else Q(0)
            w={p:u(p)/(p-2+u(p)) for p in ps}
            for p in ps:
                assert 0<=w[p]<1
                assert (1+(u(p)-2)/p)*w[p]==u(p)/p
                count+=1
    print('local probabilities',count)


def finite():
    period_test()
    truncate()
    independent()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(508,'TransferOfSievedSquares')
