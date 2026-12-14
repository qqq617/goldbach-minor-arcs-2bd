"""Two rational dilations, partitioning modular collisions by exact identities."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd
from check_574 import samples,small_boxes


def red(z,p):
    return z.numerator*pow(z.denominator,-1,p)%p


def pairs(u,r,P,F,shifts):
    rows=defaultdict(list)
    for i,(a,b) in enumerate(shifts):
        if gcd(a.numerator*a.denominator*b.numerator*b.denominator,u*r)>1:
            continue
        for l,g,x,y in samples(u,r,P,F):
            d=u-l*g
            key=red(a*x,u),red(b*y,r)
            rows[key].append((i,a,b,l,g,-a/l,b*g/d))
    return rows


def finite():
    cases=Counter()
    weights=0
    projections=0
    B=list(map(Q,[-2,-1,1,2,3,5,11,'1/2','2/3']))
    shifts=list(product(B,B))
    for u,r,P,F in small_boxes():
        rows=pairs(u,r,P,F,shifts)
        z=lambda i,u,r: ((i*i+r*u+3*i)%11)-5
        actual=sum(sum(z(v[0],u,r) for v in group)**2 for group in rows.values())
        by_pairs=0
        for group in rows.values():
            for (i,a,b,l,g,x,y),(j,s,t,m,h,X,Y) in product(group,repeat=2):
                by_pairs+=z(i,u,r)*z(j,u,r)
                assert (a*m-s*l).numerator%u==0
                D=b*g*(u-m*h)-t*h*(u-l*g)
                assert D.numerator%r==0
                if y==Y:
                    assert D==0 and (a/b-s/t).numerator%u==0
                    assert red(b*(-Q(1,l)),u)==red(t*(-Q(1,m)),u)
                    if b==t:
                        assert (l,g)==(m,h)
                    projections+=int(a/b!=s/t)
                    cases[2]+=1
                elif x==X:
                    assert D!=0 and a*m==s*l
                    cases[1]+=1
                else:
                    assert D!=0 and a*m!=s*l
                    cases[0]+=1
        assert actual==by_pairs
        weights+=actual
    assert all(cases[k] for k in range(3)) and projections
    print('collisions by identity, slopes equal only modulo u, weighted square',
          sorted(cases.items()),projections,weights)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(579,'TwoCoordinateRationalDilations')
