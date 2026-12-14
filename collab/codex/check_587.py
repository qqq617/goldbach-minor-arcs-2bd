"""Reduction of a selected row and the product of the lift and common factor."""
from collections import defaultdict
from math import gcd
from fractions import Fraction as Q


def finite():
    n=ex=delete=0
    for u in range(3,20):
        for r in range(5,22):
            c=u*r
            for X in range(c):
                if gcd(u,X)>1:continue
                b=gcd(c,X)
                y,v=X//b,c//b
                assert r%b==0 and gcd(y,v)==gcd(b,u)==1
                for s in (5,7,11,13,17,19):
                    if b%s==0:
                        delete+=1
                        assert c%s==0
                    elif v%s:
                        assert Q(X*pow(s,-1,c)%c,c)==Q(y*pow(s,-1,v)%v,v)
                n+=1
    cases=hits=0
    for u in range(5,45):
        for a in range(u):
            if a==0:
                ex+=1
                continue
            for B in (1,2,4,8,16,32):
                for J in (1,3,5):
                    data=defaultdict(list)
                    lo=-2*B*(u//J)
                    hi=-lo
                    for b in range(B,2*B):
                        if gcd(b,u)>1:continue
                        t=a*pow(b,-1,u)%u
                        if 2*t>u:t-=u
                        if abs(t)*J>u: continue
                        assert t!=0 and (b*t-a)%u==0
                        data[b*t].append((b,t))
                        hits+=1
                    assert all(lo<=k<=hi for k in data)
                    assert len(data)<=1+Q(4*B,J)
                    for k,values in data.items():
                        assert all(k%b==0 for b,t in values)
                        assert len(values)==len({b for b,t in values})
                    cases+=1
    print('positions, deleted denominator incidences, product windows, hits, zero residues',
          n,delete,cases,hits,ex)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(587,'DivisorAveragesInInverseRows')
