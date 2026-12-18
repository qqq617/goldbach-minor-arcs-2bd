#!/usr/bin/env python3
"""Exact color counts, padded orbit Hölder, and three parameter corners."""
from itertools import product
from fractions import Fraction as F
from math import gcd

def check():
    inputs=[(".28995",".29005"),(".29989",".300185"),(".5624",".5625")]
    C=list(product(*(list(map(F,R)) for R in inputs)))
    def get(z,s,q):
        K=z+s+q-1; P=q-s
        return (2*K-s-F(".0054"),F(".10")+2*K-s-P,F(".2568")+2*K-s-P)
    r=[max(get(*c)[i] for c in C) for i in range(3)]
    assert r==list(map(F,("-.000115","-.157030","-.000230")))
    colors=0
    assignments=list(product(range(4),repeat=5))
    for p in product(range(5),repeat=4):
        got=sum(all(e[p[i]]==i for i in range(4)) for e in assignments)
        assert got==(4 if len(set(p))==4 else 0)
        colors+=1
    orbits=0
    for j in (15,20,24,35,45,77):
        T=[[((x+2*i)%9-4) if gcd(x,j)==1 else 0 for x in range(j)]
                               for i in range(4)]
        prodnorm=1
        for t in T: prodnorm*=sum(x**4 for x in t)
        for k in range(1,j+1):
            if j%k:continue
            q=j//k
            for h in range(-5,6):
                vals=[]
                for ell in range(k):
                    a=h+ell*q
                    val=sum(abs(T[0][x]*T[1][x]*T[2][(x+a)%j]*T[3][(x+a)%j])
                                    for x in range(j))
                    assert val**4<=prodnorm
                    vals.append(val)
                assert (F(sum(vals),k))**4<=prodnorm
                orbits+=1
    print("exact exponents, color cases, orbit averages:",*[float(x) for x in r],colors,orbits)
if __name__=="__main__":check()
