"""Finite restricted sample norm and maximal rectangles."""
from cmath import exp
from math import pi
from itertools import product
from fractions import Fraction as Q
from collections import Counter
from check_574 import small_boxes
from check_579 import pairs


def finite():
    n=m=0
    shifts=list(product(map(Q,[-1,1,2,'3/2']),map(Q,[1,2,'4/3',11])))
    total=Counter()
    norm=0.
    A,B=[3,5,7,11,13],[-2,-1,1,2]
    boxes=[[(i,j) for i in range(a,b+1) for j in range(p,q+1)]
           for a in range(len(A)) for b in range(a,len(A))
           for p in range(len(B)) for q in range(p,len(B))]
    for u,r,P,F in small_boxes():
        c=u*r
        rows=pairs(u,r,P,F,shifts)
        for (x,y),cells in rows.items():
            z=(x+(y-x)*u*pow(u,-1,r))%c
            assert z%u==x and z%r==y
            W={(i,j):0j if c%s==0 else (i+1j*j)/6*exp(2j*pi*((a*z*pow(s,-1,c))%c)/c)
               for i,s in enumerate(A) for j,a in enumerate(B)}
            best=max(abs(sum(W[h] for h in I))**2 for I in boxes)
            norm+=best**2
            for i,*_ in cells:
                total[i]+=best
                m+=1
            n+=1
    dual=0.
    counts=Counter()
    for u,r,P,F in small_boxes():
        for cells in pairs(u,r,P,F,shifts).values():
            dual+=sum(total[v[0]] for v in cells)**2
            for v in cells:
                counts[v[0]]+=len(cells)
    E=sum(x*x for x in total.values())
    assert E*E<=norm*dual*(1+1e-12)
    assert dual<=E*max(counts.values())*(1+1e-12)
    for mask in (0,1,2,3,7):
        totalE=0.
        for h in product([-1,1],repeat=4):
            vals=[(k+1+1j*mask*k)/4 for k in range(4)]
            z=sum(a*b for a,b in zip(h,vals))
            totalE+=abs(z)**4/16
        assert sum(abs(v)**2 for v in vals)**2<=totalE+1e-12
    print('positions, incidences, rectangles per position, Cauchy ratio',
           n,m,len(boxes),E*E/(dual*norm))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(580,'LargeValuesOnDilatedSamples')
