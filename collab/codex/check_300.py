"""Algebraic and finite multiplicity tests for the two averages in 300."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import isqrt
from check_296 import run_lean


def order_of_summation():
    total = multi = 0
    for S in (6,12,24,48):
        primes = [p for p in range(S,2*S)
                  if all(p % a for a in range(2,isqrt(p)+1))]
        left = defaultdict(int)
        right = defaultdict(int)
        for s,l in product(primes,range(1,2*S)):
            if l % s == 0:
                continue
            for d in range(1,s*l+1):
                if s*l % d == 0:
                    left[d,s*l//d] += 1
        for d,c in left:
            for s in primes:
                if d*c % s == 0 and d*c < 2*s*S and (d*c//s) % s:
                    right[d,c] += 1
        assert left == right
        total += sum(left.values())
        multi += sum(n > 1 for n in left.values())
    assert multi > 0
    print("old levels, repeated (D0,C):",total,multi)


def scales():
    count = 0
    for y,z in product(map(Q,("7/4","15/8","63/32","2")),
                       map(Q,("-3/2","-1/32",0,"1/32"))):
        s = Q(1)
        for x,u,v,r in product((Q("7/8"),s),(y/8,s/4,3*s/8),
                               (Q(0),max(Q(0),z/2),Q(1)),(s/4,s/2,3*s/4,7*s/8,s)):
            p = x+y-s-z
            assert p >= s
            for d in (Q(0),p/3,p):
                for b in (Q(0),d/2,d):
                    o = 2*v-z
                    left = (-d+max(2*v,-(p-d)/4+9*v)/3
                            -d-u+max(0,s+b+u-y)+max(0,u+r-s)
                            +max(Q(0),s+d-x-b-u-o)/3+max(Q(0),s+d+y-x-2*b-2*u-o)/3)
                    right = (max(0,-3*z/16)+max(2*v,-p/4+9*v)/3+max(0,-o)+s-x
                             +max(0,r-3*s/4)+y/8-53*d/48)
                    assert isinstance(left,Q) and isinstance(right,Q)
                    assert left <= right, (y,z,x,u,v,d,b,left,right)
                    count += 1
    print("Holder and summable old-level powers:",count)


if __name__ == "__main__":
    order_of_summation()
    scales()
    run_lean(300,"TwoLevelAverages")
