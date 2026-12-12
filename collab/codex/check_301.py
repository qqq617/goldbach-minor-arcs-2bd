"""Finite integer counts and rational identities from note 301."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt
from check_296 import run_lean


def counts():
    tested = Counter()
    for S in (7,13,23,43,71):
        P = [p for p in range(S,2*S) if all(p % j for j in range(2,isqrt(p)+1))]
        for H in (1,3,5,7,11):
            if 2*H >= S:
                continue
            freq = [i for i in range(-H,H+1) if i]
            for K in [1,2,4,8,16,32,64,128,256,512,1024]:
                if K > 4*H*S:
                    continue
                count = Counter()
                for s,t in product(P,repeat=2):
                    if s == t:
                        continue
                    det = Counter()
                    for h,k in product(freq,repeat=2):
                        a = h*t-k*s
                        if a not in range(K,2*K):
                            continue
                        det[a] += 1
                        count[h,k,a] += 1
                        assert a % gcd(h,k) == 0 and gcd(a,s*t) == 1
                        tested['lines'] += 1
                        tested['D>H'] += (4*S>K)
                    assert max(det.values(),default=0) <= 1
                    for v in range(1,1+K//S):
                        if gcd(v,s*t) != 1:
                            continue
                        n = sum(h%v==0 for h in det)
                        assert n*S*v <= 4*H*K
                        tested['v'] += 1
                        tested['nontrivial'] += n>0 and v>1
                total = 0
                for (h,k,a),c in count.items():
                    d,m = gcd(h,k),max(abs(h),abs(k))
                    assert c*m <= S*d+m
                    total += c
                assert total <= 32*S*K*H
    assert min(tested.values()) > 0
    print(dict(tested))


def scales():
    c = 0
    s = Q(1)
    for i in range(65):
        h = Q(i,64)
        p = max(Q(0),s/4-h)
        bound = max(Q(0),min(2*h/3,(10*s-27*h+40*p)/67))
        for k in range(i+1):
            d = Q(k,64)
            for v in (Q(0),(h-d)/2,h-d):
                first = 2*h/3-5*(d+v)/3
                second = p+s/4+d/8+9*v/8-9*h/8
                assert (27*first+40*second)/67 == (10*s-27*h+40*p-40*d)/67
                assert min(first,max(p-d,second))+7*d/32 <= bound
                if h <= s/8:
                    assert bound == 2*h/3
                for t in (Q(0), -2*(s-h)-(d+v),-2*s):
                    assert -7*t/32+min(-(s-h+d+v),t+(s-h)) <= 0
                    c += 1
    print("rational scales:",c)


if __name__ == "__main__":
    counts()
    scales()
    run_lean(301,"VariableHeckeDivisor")
