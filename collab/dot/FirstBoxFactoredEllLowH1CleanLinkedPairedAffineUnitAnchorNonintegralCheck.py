#!/usr/bin/env python3
"""Three-angle rank, composite anchor digit gates, and original-scale corner."""
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def main():
    nr=nq=ny=nb=0
    for pair in combinations(range(4),2):
        ang=[(0,0)]*4
        singles=[i for i in range(4) if i not in pair]
        ang[singles[0]]=(1,0);ang[singles[1]]=(0,1)
        forms=[(x-ang[0][0],y-ang[0][1]) for x,y in ang[1:]]
        assert any(det(x,y) for x,y in combinations(forms,2))
        h=forms[0]
        if h!=(0,0):
            assert any(det(h,k) for k in forms[1:])
        else:
            assert det(*forms[1:])
        ds=(-ang[0][0],-ang[0][1])
        assert ds==(0,0) if 0 in pair else ds in ((-1,0),(0,-1))
        nr+=1
    for r,s in ((13,17),(19,23)):
        q=r*s
        for a,c in product(range(-15,16),range(-13,14)):
            if not c or a%c==0 or gcd(c,q)!=1:continue
            y0=(a*pow(c,-1,q))%q
            for y in (y0-q,y0,y0+q):
                assert (a-c*y)%q==0 and a-c*y!=0
                ny+=1
            for k in range(-11,12):
                assert int(gcd(k,q)==1)==1-int(k%r==0)-int(k%s==0)+int(k%q==0)
                v=r*k
                assert (F(v*a*pow(c,-1,q),q)-F(k*a*pow(c,-1,s),s)).denominator==1
                nq+=1
        pairs=[r*s for r,s in product((13,19,29),(17,23,31))]
        for m,n in product(pairs,repeat=2):
            ns=sum((m-n)%d==0 for d in (3,5,7,11))
            if m!=n:assert ns<=len([k for k in range(1,abs(m-n)+1) if (m-n)%k==0])
            nb+=1
    v=max(F(s)+(F(n)+F(q)-1)/4-F(B) for s,n,q,B in
          product((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903")))
    assert v==F('-.0265775')
    print("angle ranks, q IE and exponent, common carrier, products",nr,nq,ny,nb)
    print("corner",v)
if __name__=='__main__':main()
