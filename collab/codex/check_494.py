"""Exact finite costs for the larger range of graph primes in note 494."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import prod


def bounds():
    count=0
    for b in range(1,5000):
        t=Q(b,10000)
        delta=(1-2*t)/10
        n=t+2*delta
        k=t+3*delta
        h=t+delta
        assert t<h<n<k
        assert n+h==k+t<1
        assert t<(t+Q(1,2))/2<Q(1,2)
        for G in (4,21,208):
            K=int((2*G+6)/delta)+1
            assert (2-delta*K)/2<-G-2
            count+=1
    print('path and modulus budgets',count)


def fresh_or_old():
    count=0
    for ps in ((3,5,7),(11,13,17,19),(23,29,31,37,41)):
        mass=sum(Q(1,p) for p in ps)
        weights={():Q(1)}
        for i in range(1,10):
            new={}
            for old,m in weights.items():
                c=Q(0)
                for p in ps:
                    s=tuple(sorted(set(old+(p,))))
                    factor=Q(1,mass) if p in old else Q(1,mass*(p+1))
                    c+=factor
                    new[s]=new.get(s,Q(0))+m*factor
                assert c<=len(old)/mass+1
                count+=1
            assert sum(new.values())<=sum(weights.values())*(1+Q(i-1,mass))
            weights=new
    print('absolute label transitions',count)


def damping():
    count=0
    for ps in ((2,3,5,7),(5,11,13,17,19),(11,13,17,19,23,37)):
        for m in (1,3,5):
            z=[Q(1,1)-Q(1,4)**m for p in ps]
            w=[a/(p+1) for a,p in zip(z,ps)]
            exact=prod(1-t for t in w)
            running=Q(1)
            for i in range(1,len(ps)+1):
                term=sum(prod(t) for t in combinations(w,i))
                prev=running
                running+=(-1)**i*term
                assert min(prev,running)<=exact<=max(prev,running)
                assert abs(prev-running)==term
                assert term*prod(range(1,i+1))<=sum(w)**i
                count+=1
    print('Bonferroni gaps',count)


def ranges():
    n=0
    for j in range(1,201):
        ep=Q(j,1000)
        a=ep/8
        theta=Q(1,2)-a
        for K in (1,5,100,10000):
            M=int(4*K/ep)+1
            width=(Q(1,2)-ep/2)/M
            step=(theta-a)/M
            assert a>0 and step>width
            assert a+(M-1)*step+width<theta
            assert (M-K)*width>Q(1,2)-ep
            n+=1
    print('empty-band widths',n)


def finite():
    bounds()
    fresh_or_old()
    damping()
    ranges()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(494,'LongerLabelIntervals')
