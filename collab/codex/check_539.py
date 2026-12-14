"""Line coordinates, uniqueness and the divisor of the complementary vector."""
from itertools import product
from math import gcd


def finite():
    count=lines=nonunit=0
    for A,d,r in product((42,64,195,216,240),(7,11,13),(17,19,23)):
        if gcd(A,d*r)>1:
            continue
        pairs={}
        for n in range(-100,101):
            if gcd(n,d)>1:
                continue
            l=-A*pow(r*n,-1,d)%d
            assert 0<l<d
            b=(A+l*r*n)//d
            assert d*b-l*r*n==A and gcd(l*r,b)==gcd(A,l)
            assert d==A*pow(b,-1,r)%r
            assert (l,b) not in pairs
            pairs[l,b]=n
            nonunit+=gcd(A,l)>1
            lines+=1
            for m,g in product((-1,0,1,2,3),range(1,7)):
                u=m*d+g*l
                c,x=r*u,m*r*n+g*b
                assert d*x-c*n==A*g and u*b-l*x==A*m
                assert g==(d*x-c*n)//A and m==(u*b-l*x)//A
                assert (c//r-m*d)//g==l
                if m:
                    assert x%r and gcd(c,x)==gcd(u,A*g)
                count+=1
    assert 0<nonunit<lines
    print('lines, nonunit l, positions',lines,nonunit,count)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(539,'OneLineForTheRetainedRightPrime')
