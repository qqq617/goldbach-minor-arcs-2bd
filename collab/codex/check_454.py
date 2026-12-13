"""Sparse determinant frequencies. All tests use integers and exact rational scales."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from collections import Counter,defaultdict
from check_449 import labels,divisors
from check_451 import units


def reduced():
    num=res=0
    for sigma,V in product(list(range(-4,0))+list(range(1,51)),[1,2,4,8,16,32]):
        groups=defaultdict(Counter)
        for L in range(V,2*V):
            g=gcd(L,sigma)
            for h in units(L):
                x=Q((sigma*h)%L,L)
                assert x.denominator==L//g
                groups[g][x]+=1
        for g,table in groups.items():
            vec=sorted(table)
            assert max(table.values())<=g
            assert all(b-a>=Q(g*g,4*V*V) for a,b in zip(vec,vec[1:]+[1+vec[0]]))
            num+=1
            res+=sum(table.values())
    print('reduced families',num,'frequencies',res)


def energy():
    exc=ordinary=0
    for p,v,R in ((12,5,4),(35,2,6),(11,3,5)):
        for B,C in ((1,1),(2,3),(p//2,p),(p,2*p),(3,5)):
            for u in range(1,1+p*v*R//C):
                for d in divisors(u):
                    if d>2*v*R:continue
                    L=u//d
                    a,b=[list(labels(p,v,R,k,u,d)) for k in (B,-C)]
                    cnt=Counter(i*j%L for r,i,z in a for s,j,w in b)
                    E=sum(m*m for m in cnt.values())
                    assert E<=len(a)**2*len(b)**2
                    if (L*B)%p:
                        upper=2*max([len(divisors(abs(p*z-L*B))) for r,i,z in a] or [1])
                        assert len(a)<=upper*(1+Q(4*R,d))
                        ordinary+=1
                    else:
                        assert Q(1,L)<=Q(B,p)
                        exc+=1
    print('small d',ordinary,'exception',exc)


def finite():
    reduced()
    energy()
    c=0
    for D,V,Z,M,N in product(range(1,11),[1,3,5,9,13,23],[1,7,29],[1,13,43],[5,32,101]):
        for g in divisors(V):
            h=Q(D*V,g)*(1+Q(Z*Z,D*D*V))
            k=Q(D*g,V)*(Q(V*V,g*g)+N)*M
            assert h*k==(Q((D*V)**2,g*g)+D*D*N)*M*(1+Q(Z*Z,D*D*V))
            c+=1
    print('squared large-sieve coefficients',c)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(454,'AdditiveSieveOnDeterminants')
