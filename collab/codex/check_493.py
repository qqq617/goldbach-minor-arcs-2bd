"""Complete Mobius prefix after selecting the right labels, 493."""
from fractions import Fraction as Q
from math import gcd,lcm,prod
from itertools import product,combinations
from functools import lru_cache
from check_488 import mobius


@lru_cache(maxsize=None)
def ds(n):
    t=[]
    d=1
    while d*d<=n:
        if n%d==0:
            t.append(d)
            if d*d<n:t.append(n//d)
        d+=1
    return t


@lru_cache(maxsize=None)
def phi(n):
    return sum(mobius(d)*(n//d) for d in ds(n))


def short():
    c=0
    for A,s in product((6,14,25,35,66,72,143),(1,2,3,6,10,15,21,30,35,42,77,105)):
        if gcd(A,s)>1:continue
        for U in range(1,107):
            left=sum(Q(mobius(e),phi(lcm(e,s))) for e in range(1,U+1) if gcd(e,A)==1)
            right=Q(0)
            for d in ds(s):
                inner=sum(Q(mobius(j),phi(j)) for j in range(1,U//d+1) if gcd(j,A*s)==1)
                right+=Q(mobius(d),phi(s))*inner
            assert left==right
            c+=1
    print('short principal identities',c)


def subsets(t):
    return [s for j in range(len(t)+1) for s in combinations(t,j)]


def labels():
    groups=((2,3),(5,7),(11,13))
    labels=tuple(p for ps in groups for p in ps)
    c=t=0
    for ss in subsets(labels):
        nn=[len(set(ps)&set(ss)) for ps in groups]
        if min(nn)==0:continue
        for b,z in product((17,19),(1,17,19,17**2,17*19,23,23*29)):
            y=prod(ss)*z
            for U in (1,2,5,10,31,60,80,107,360):
                value=Q(0)
                refs=sum(Q(mobius(e))*(int(y%(b*e)==0)-Q(1,b)) for e in ds(y) if e<=U)
                for aa in product(*(set(g)&set(ss) for g in groups)):
                    a=prod(aa)
                    h=y//a
                    assert gcd(a,h)==1
                    denom=prod(1+sum(h%p==0 for p in ps) for ps in groups)
                    assert denom==prod(nn)
                    parts=[]
                    for sub in subsets(aa):
                        d=prod(sub)
                        for j in ds(h):
                            if d*j>U:continue
                            assert gcd(d*j,a)==d
                            assert mobius(d*j)==(-1)**len(sub)*mobius(j)
                            assert (y%(b*d*j)==0)==(h%(b*j)==0)
                            parts.append(d*j)
                            value+=Q((-1)**len(sub)*mobius(j),denom)*(int(h%(b*j)==0)-Q(1,b))
                            t+=1
                    assert sorted(parts)==sorted(e for e in ds(y) if e<=U)
                assert value==refs
                c+=1
    print('complete prefix averages and divisor pairs',c,t)


def choices():
    c=0
    bands=[[(2,3),(5,7)],[(11,13),(17,19)],[(23,29),(31,37)]]
    for s in subsets([p for g in bands for band in g for p in band]):
        seen=[next((i for i,b in enumerate(g) if set(s)&set(b)),None) for g in bands]
        count=0
        for j in product(range(2),repeat=3):
            if all((set(s)&set(g[i])) and not any(set(s)&set(earlier) for earlier in g[:i])
                   for i,g in zip(j,bands)):
                count+=1
        assert count==int(None not in seen)
        c+=1
    print('first occupied subbands',c)


def finite():
    short()
    labels()
    choices()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(493,'CompleteMarkedPrefix')
