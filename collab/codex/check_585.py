"""Exact pivot choice for unequal scales and reduction away from zero."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def pivot(sequence,d):
    T=sorted(sequence,key=lambda sh:Q(*sh),reverse=True)
    q=p=w=Q(1)
    for s,h in T:
        p*=s
        w*=Q(s,h)
    den=Q(1)
    step='all'
    for i,(s,h) in enumerate(T):
        if q*s>d:
            if d<=q*h:
                step='before' if i else 'empty'
            else:
                den=Q(s,h)
                w/=den
                q*=s
                step='after'
            break
        q*=s
        den=Q(s,h)
        w/=den
    lhs=d*d*w
    rhs=q*q*w/den if step!='empty' else 0
    assert lhs<=d*d+d*p and rhs<=d*p
    return step


def finite():
    from collections import Counter
    got=Counter()
    for seq in product([(2,1),(2,2),(5,1),(7,2),(8,7),(9,3),(11,2)],repeat=3):
        for d in [Q(3,2),1,2,3,5,7,10,25,45,110,350,1000,1500]:
            got[pivot(seq,d)]+=1
    assert set(got)=={'before','empty','after','all'}
    n=0
    for c in range(2,65):
        for x in range(1,c):
            b=gcd(x,c)
            v,y=c//b,x//b
            assert v>1 and gcd(v,y)==1
            for s in range(2,23):
                if gcd(b,s)>1: continue
                assert gcd(c,s)==gcd(v,s)
                if gcd(v,s)>1: continue
                for j in (-3,1,2):
                    assert Q(x*j*pow(s,-1,c)%c,c)==Q(y*j*pow(s,-1,v)%v,v)
                    n+=1
    print('pivot cases, reduced phases',sorted(got.items()),n)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(585,'MixedMomentsOffTheZeroClass')
