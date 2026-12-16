"""Finite labelled checks for the switched divisor multiplicative pairs."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations,product
from math import gcd,prod


def incidence():
    counts=0
    labels=0
    for ss,R,H in (((11,13,17,19),20,2),((17,19,23,31),32,2),
                    ((23,31,37,41),40,3),((31,43,47,53),49,3)):
        D=prod(ss)
        by_k=defaultdict(list)
        for bs in product(tuple(a for a in range(-H,H+1) if a),repeat=4):
            n=sum((1 if i<2 else -1)*a*(D//s) for i,(a,s) in enumerate(zip(bs,ss)))
            assert gcd(n,D)==1
            for r in range(R,2*R):
                if n%r==0:
                    by_k[n//r].append((r,n,bs))
                    labels+=1
        for k,atoms in by_k.items():
            for (r,n,bs),(rp,np,bp) in product(atoms,repeat=2):
                d=gcd(r,rp)
                a,b=r//d,rp//d
                assert gcd(a,b)==1 and d!=0 and n%d==0 and n//r==np//rp==k
                cs=[]
                for s,p,q in zip(ss,bs,bp):
                    m=b*p-a*q
                    assert m%s==0
                    cs.append(m//s)
                    if not m:
                        assert p%a==q%b==0 and p//a==q//b
                assert cs[0]+cs[1]-cs[2]-cs[3]==0
                counts+=1
    return labels,counts


def corners():
    out=[]
    for z,s,v in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        h=z+s+v-1
        P=v-s
        K=h+2*s
        assert K>2*z
        ratios=(h-s,2*h-2*s,4*h-3*s,F(16,5)*h-2*s,3*h-2*s)
        gap=5*s+2*h+(K+z+P)/2-(2*z+4*s+2*h)
        baseline=4*h-2*s
        assert all(x<0 for x in ratios) and baseline>0
        out.append((*ratios,gap,baseline))
    return tuple(map(float,map(max,zip(*out))))


if __name__=="__main__":
    print(incidence(),"divisor labels and paired shifted coefficients;",
          corners(),"3 partial-branch margins, 2 all-nonzero margins, crude signed gap, raw spectrum excess")
