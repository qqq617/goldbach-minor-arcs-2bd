"""A weighted average of integer product cutoffs with a fixed high-prime range."""
from fractions import Fraction as Q
from math import isqrt
from random import Random
from check_504 import mobius_table


def finite():
    mu,pr=mobius_table(4096)
    rng=Random(511)
    n=total=exact=zero=active=0
    for c in range(2,4097):
        ds=[m for d in range(1,isqrt(c)+1) if c%d==0
            for m in ([d] if d*d==c else [d,c//d])]
        b=rng.choice(pr[30:100])
        U=rng.randrange(6,151)
        T=b*U-rng.randrange(b)
        widths=[T-b*i for i in range(1,5)]+[b*(U-3),T-b//2-2]
        weights=[1,3,7,7,3,1]
        assert all(0<S<=T and S//b<U for S in widths)
        a=sum(mu[d] for d in ds if d<=U and b*d>T)
        v=sum(mu[d] for d in ds if d<=U)
        avg=0
        for j,S in enumerate(widths):
            h=sum(mu[d] for d in ds if d<=U and S<b*d<=T)
            low=sum(mu[d] for d in ds if d<=S//b)
            assert a+h==v-low
            avg+=weights[j]*(a+h)
            total+=1
            exact+=sum(b*d==S or b*d==T for d in ds)
        smooth=sum(mu[d]*sum(w for S,w in zip(widths,weights) if b*d<=S) for d in ds)
        assert Q(avg,sum(weights))==v-Q(smooth,sum(weights))
        active+=avg!=0
        if all(b*d<=min(widths) or d>U or not mu[d] for d in ds):
            assert avg==0
            zero+=1
        n+=1
    print('rows, cutoffs, equalities, void, nonzero',n,total,exact,zero,active)
    count=0
    for i in range(18660,20001):
        for j in range(21130,21151):
            if i>18660:
                assert 1120<j-i<=2490 and 21000<j<21160
            else:
                assert i+2500<=21160
            count+=1
    print('scale cells',count)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(511,'AveragingTheLowerProduct')
