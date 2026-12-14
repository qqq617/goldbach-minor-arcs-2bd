"""Smooth enlargement of the determinant rows, prime and composite labels."""
from itertools import product
from math import gcd


def finite():
    num=pole=composite=nonunit=same=0
    for A,l,r,d in product((42,65,180,256),range(2,8),range(11,23),range(-36,37)):
        p=l*r
        if gcd(r,A)>1 or gcd(d,p)>1:
            continue
        b0=A*pow(d,-1,p)%p
        for v in range(-2,3):
            b=b0+p*v
            n=(d*b-A)//p
            assert d*b-p*n==A and A%gcd(d,n)==0 and gcd(b,r)==1
            assert (n%d==0)==(A%d==0)
            num+=1
            pole+=n%d==0
            composite+=any(d%a==0 for a in range(2,abs(d)))
            nonunit+=gcd(l,A)>1
            for g in (-3,-2,-1,1,2,3):
                c=r*(d+g*l)
                X=r*n+g*b
                assert X%r and c and d*X-n*c==A*g
                k=gcd(c,X)
                q=gcd(g,r)
                assert k%q==0 and gcd(q,A)==1
                assert A%(k//q)==0 and (d+g*l)%(k//q)==0
                same+=1
    assert 0<pole<num and composite and nonunit
    print('rows, exceptional, composite d, nonunit l, shifts',num,pole,composite,nonunit,same)
    for z,f,h in product((289950,290050),(27340,27835),(152240,152735)):
        assert 2*h-z-f<=-11820
    print('zero slope corners',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(544,'SmoothColumnsOnTheDeterminantLine')
