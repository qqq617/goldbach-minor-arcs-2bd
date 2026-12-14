"""Determinant lifts, including composite shifts with (g,A)>1."""
from itertools import product
from math import gcd


def finite():
    hits = shared = bad = shifts = 0
    for A in (210, 4097, 4096, 6210, 8820):
        for u, d, r in product((11, 13, 17, 19, 23, 29, 31),
                               (5, 7, 11, 13), (37, 41, 43)):
            c = u*r
            if u<=d or gcd(c*d,A)>1 or gcd(c,d)>1:
                continue
            for g in range(1, u-d+1):
                if (u-d)%g or gcd(g,c*d)>1:
                    continue
                l=(u-d)//g
                if gcd(l,A)>1:
                    continue
                x=A*g*pow(d,-1,c)%c
                y=(d*x-A*g)//c
                assert gcd(x,c)==gcd(y,d)==1
                assert d*x-c*y==A*g
                assert (x-r*y)%g==0
                assert d*((x-r*y)//g)-l*r*y==A
                for i in range(-3,4):
                    X,Y=x+i*c,y+i*d
                    a=-A*pow(Y,-1,d)%d
                    b=(A+a*Y)//d
                    m=(c-g*a)//d
                    assert (m*d+g*a,m*Y+g*b)==(c,X)
                    assert gcd(m,g)==1
                    for e in (5,7,11,13):
                        if gcd(e,A)>1:
                            continue
                        w=X*e*pow(c,-1,A)%A
                        if 2*w>A:
                            w-=A
                        assert (d*w-e*Y)%A==0
                        if d*abs(w)+e*abs(Y)<A:
                            assert d*w==e*Y
                            shifts+=1
                        else:
                            bad+=1
                    hits+=1
                    shared+=gcd(g,A)>1
    assert hits and 0<shared<hits and shifts and bad
    print('lifts, shared g, unique directions, outside bound',
          hits,shared,shifts,bad)
    n=0
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f,h=z+s-q,z+s+q-10**6
        v=s-h
        assert 2*z+s+v==10**6+f
        assert 27340<=f<=27835 and 152240<=h<=152735
        assert 147450<=v<=147650 and 2*z+v<=727750
        assert 2*h-s<=5285 and 3*h-2*z<=-121890
        n+=1
    print('corners',n)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(534,'ShortDirectionAtTheFirstBox')
