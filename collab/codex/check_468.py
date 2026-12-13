"""Both transformed rows and possible Hecke divisors of 468."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from check_449 import divisors


def finite():
    D=Q(25,32)
    raw=short=long=large=0
    for s in (40,60,80):
        for a in range(1,s//8+1):
            for h in range(max(3*a,s//3),s-a,2):
                r=s+a-h
                if 2*a>Q(9,16)*r:continue
                f=Q(3,4)*s-Q(3,2)*a-r
                if f<=0:continue
                raw+=1
                for e in range(0,h+1,2):
                    if e>=h-a:
                        assert h+a-2*e<=0
                        large+=1
                        continue
                    for i in (0,1):
                        k=2*a+r-2*a*i
                        M=s+r+e-2*a*i
                        assert M<=2*s
                        for y in (0,M,-M,2*a-r-e-k):
                            z=min(0,y)
                            t=M+z
                            if 2*t<=3*s:
                                assert D*z+min(k,2*a-r-e-z)<=2*a-Q(9,16)*r-D*e
                                short+=1
                            else:
                                assert min(e,f)-e+Q(3,2)*a+t-Q(7,4)*s<=0
                                long+=1
    divs=counts=0
    for A,G in product(range(2,180,3),(1,2,5,13,24)):
        pool=set()
        for g in range(1,G+1):
            for e in divisors(A*g):
                assert A%gcd(A,e)==0 and g%(e//gcd(A,e))==0
                pool.add(e)
                divs+=1
        bound=len(divisors(A))*G
        assert len(pool)<=bound
        for h in range(0,max(pool).bit_length()+1):
            assert sum(2**h<=e<2**(h+1) for e in pool)<=min(2**h,bound)
            counts+=1
    print('parameters',raw,'short',short,'long',long,'untransformed',large)
    print('divisors',divs,'union tests',counts)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(468,'DilationDivisorSum')
