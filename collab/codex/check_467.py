"""Homogeneous scales and a finite formal product expansion for 467."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def finite():
    powers=prod_count=units=nonunits=0
    for s in (4,8,12,16,20):
        for p,j,t in product(range(s//8+1),range(1,s+1),range(3*s//2,2*s+1)):
            for d in range((j+t-2*s)//2+1):
                x,y=j-d,t-d
                assert 2*d<=s and 2*p+s<=y and 5*s<=4*y
                assert 2*s<=x+y<=3*s and j+t-3*s<=0
                powers+=1
    for s,x,y,p,D in product((8,15,38),(1,2,11),(20,32,50),(1,3,4),(1,5,8)):
        l=Q(x*y,s*s)
        h=Q(D,2)
        for z in (Q(1,5),Q(1),Q(5),Q(2,3)):
            assert l/s*(h*s/x+Q(s*s,y))==h*y/(s*s)+Q(x,s)
            assert l/(z*p)*p*h*s/x==h*y/(z*s)
            prod_count+=1
    for q in (35,77,143):
        a=Counter()
        b=Counter()
        for j,m in product(range(1,33),range(1,106)):
            for d in range(1,gcd(j,m)+1):
                if gcd(j,m)%d:continue
                a[gcd(q,j)>1,d,j*m//(d*d)]+=1
                if gcd(q,j)>1:nonunits+=1
                else:units+=1
        for d in range(1,33):
            for i,k in product(range(1,32//d+1),range(1,105//d+1)):
                b[gcd(q,d*i)>1,d,i*k]+=1
        assert a==b
    print('scale checks',powers,'normalizations',prod_count,'unit terms',units,'removed',nonunits)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(467,'LongDilationMoment')
