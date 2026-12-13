"""Exact checks for the artificial tables in 423, without sampling."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def check_mixing(stats):
    for n in range(2,16):
        for H in (Q(4),Q(13,3),Q(7),Q(21,2),Q(16)):
            mean=n/H
            m=mean.numerator//mean.denominator
            a=mean-m
            b=(n*(H-1)-H**2*a*(1-a))/(n*(n-1))
            if n<=H:
                assert b==1
            else:
                assert b>=H/(2*n)
            z=Q()
            ez=Q()
            for k,pr in ((m,1-a),(m+1,a)):
                if not pr:
                    continue
                for picked in combinations(range(n),k):
                    p=pr/comb(n,k)
                    x=H*(0 in picked)-1
                    y=H*(1 in picked)-1
                    ez+=p*x
                    z+=p*x*y
                    stats['subsets']+=1
            assert ez==0 and z==-b
            stats['covariances']+=1
            for share in (Q(0),Q(1,64),b/(1+b)):
                w=share/((1-share)*b)
                assert 0<=w<=1
                assert share+(1-share)*w*z==0
                stats['mixtures']+=1
            # Independent thinning must preserve both conditional moments.
            for p,q in ((Q(1,2),Q(4,5)),(Q(5,8),Q(1))):
                for a1 in (0,1):
                    for a2 in (0,1):
                        avg=0
                        for keep1,p1 in ((1,p),(0,1-p)):
                            for keep2,p2 in ((1,q),(0,1-q)):
                                avg+=p1*p2*(H/p*a1*keep1-1)*(H/q*a2*keep2-1)
                        assert avg==(H*a1-1)*(H*a2-1)
                        stats['thinnings']+=1


def check_slots(stats):
    # Uniform assignment of distinct indices, tested on all marked subsets.
    for n in range(2,12):
        for k in range(n+1):
            for j in range(n+1):
                counts=Counter(sum(i<j for i in s) for s in combinations(range(n),k))
                total=comb(n,k)
                avg=Q(sum(u*h for u,h in counts.items()),total)
                assert avg==Q(k*j,n)
                for z in (Q(1,2),Q(3,2)):
                    moment=sum(h*z**u for u,h in counts.items())/total
                    assert moment<=(1+(z-1)*Q(j,n))**k
                    stats['exponential']+=1


def finite():
    stats=Counter()
    check_mixing(stats)
    check_slots(stats)
    # All numbers below are in 1/10000 of the exponent.
    S,D,R,F,H=2300,3100,625,400,1650
    C,Ds=S+D+R,D+R
    N=C+Ds
    T,V=S-F,S-H
    W=Ds-1000
    M=T-H
    err=8400
    assert W>R>F and W-Ds<-F
    assert C+W-F==8350<err
    assert 2*err-N-4*H==450
    assert T+err-(N+H-F)==-700
    assert M-F==-150 and 2*M-F==100
    assert F+M==V and F+M//2<V
    print(stats)
    print('exact concentration and critical exponent checks passed')


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(423,'SectorCountermodel')
