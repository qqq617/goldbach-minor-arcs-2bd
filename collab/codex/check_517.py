"""Injectivity at a fixed cofactor and the continuous right-prime test."""
from check_504 import mobius_table
from itertools import product
from math import gcd
from fractions import Fraction as Q


def images():
    _,ps=mobius_table(120)
    rows=coeffs=im=0
    for u in range(32,81):
        for r in (19,23,29,31,37):
            c=u*r
            A=2*3*5*13*17
            if gcd(A,c)>1:
                continue
            book={}
            for d in range(7,u):
                if gcd(d,c)>1:
                    continue
                for g in range(1,18):
                    if (u-d)%g:
                        continue
                    l=(u-d)//g
                    x=A*g*pow(d,-1,c)%c
                    assert x and gcd(d,g)==1 and g*d<c
                    assert x not in book
                    book[x]=d,g
                    rows+=1
                    for s in ps:
                        if s<19 or gcd(s,c)>1:
                            continue
                        assert (x*pow(s,-1,c)-A*g*pow(d*s,-1,c))%c==0
                        i=pow(d*s,-1,c)
                        m=A*(1+l*g*s*i)//u
                        assert m*u%(l*s)==A%(l*s)
                        assert m*d%(l*r)==A%(l*r)
                        coeffs+=1
            im+=len(book)
    print('quotient rows, images, reciprocal phases and CRT pairs',rows,im,coeffs)


def planar():
    hits=cases=0
    for ni,si,qi in product(range(220,352,5), range(198,331,4), range(5290,5626,25)):
        n,s,q=Q(ni,1000),Q(si,1000),Q(qi,10000)
        h=n+s+q-1
        f=n+s-q
        a=2*h-min(s,n)
        b=max(2*n+s,n+2*s)+2*q-2
        assert a==b
        cases+=1
        if 0<f<Q('.1336') and n+s<Q(2,3) and n<2*s and b<0:
            assert h<s and h<n and f<s and 3*s+2*q<2+max(0,s-n)
            hits+=1
    print('triples, accepted',cases,hits)


def boxes():
    vals=[]
    for n,s,p,e in product((28695,28705),(28965,29390),
                           (49995,50000),(6245,6250)):
        q=p+e
        f=n+s-q
        h=n+s+q-100000
        vals.append((f,2*h-s,2*h-n))
        assert 1400<f<1900 and 2*h-s<=-700 and 2*h-n<=-15
    print('II vertices, maxima (1e-5)',len(vals),list(map(max,zip(*vals))))
    for s,verdict in [(Q('.2939'),True),(Q('.294'),False),(Q('.295'),False)]:
        n=Q('.287')
        q=Q('.5625')
        assert (2*(n+s+q-1)<min(n,s))==verdict


def finite():
    images()
    planar()
    boxes()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(517,'RightPrimeAsAProjectiveSample')
