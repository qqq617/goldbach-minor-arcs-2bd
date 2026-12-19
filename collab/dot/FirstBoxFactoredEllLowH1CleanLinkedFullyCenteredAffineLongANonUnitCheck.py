#!/usr/bin/env python3
"""Actual first marked roles, degenerate products, and original corner."""
from fractions import Fraction as F
from itertools import product
def main():
    roles=((29,31),(37,41),(43,47),(53,59))
    ns=0; np=0; nb=0
    for pp in product(*roles):
        for a in range(-415,416):
            if not a:continue
            marks=[i for i,p in enumerate(pp) if a%p==0]
            assert sum(a%p==0 and all(a%pp[j] for j in range(i)) for i,p in enumerate(pp))==bool(marks)
            for i in marks:
                p=pp[i]
                for c in (1,2,3,11):
                    assert a*pow(c,-1,p)%p==0
                    ns+=1
        for i in range(4):
            rem=[j for j in range(4) if j!=i]
            left,right=roles[rem[1]],roles[rem[2]]
            pairs=[(p*q,p,q) for p,q in product(left,right)]
            for (m,p,q),(n,r,s) in product(pairs,repeat=2):
                assert (m==n)==(p==r and q==s)
                np+=1
                if m!=n:
                    for d in (13,17,19,23):
                        if (m-n)%d==0:
                            assert d<=abs(m-n);nb+=1
    ex=max(F(s)+(F(n)+F(q)-1)/4-F(B)
           for s,n,q,B in product((".29989",".300185"),(".28995",".29005"),
                                 (".5624",".5625"),(".2899",".2903")))
    assert ex==F('-.0265775')
    print("marks, ordered products, off divisors",ns,np,nb,"corner",ex)
if __name__=='__main__':main()
