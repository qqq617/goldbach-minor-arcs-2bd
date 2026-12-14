"""Reduced cofactor fibres, double congruences and projective moment cost."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def fibres():
    rows=trials=same=0
    worst=0
    for u,r,A in product(range(23,53),(17,19,23,31,34,46),(7,10,11)):
        c=u*r
        if gcd(A,c)>1:
            continue
        book={}
        for d,g,j in product(range(3,u),range(1,13),range(1,13)):
            if (u-d)%g or gcd(c,d*j)>1:
                continue
            if 12*u*12>=c and g*d*j>=c:
                continue
            # All cross products need to be small, not only g*d*j.
            if 12*d*j>=c:
                continue
            x=A*g*pow(d*j,-1,c)%c
            assert x
            b=gcd(g,j)
            key=(g//b,d*(j//b))
            assert gcd(*key)==1
            if x in book:
                assert book[x][0]==key
                same+=1
            else:
                book[x]=key,{}
            at=book[x][1].setdefault(b,set())
            assert d not in at
            at.add(d)
            worst=max(worst,len(at))
            rows+=1
            for v in [13,17,19,23]:
                if gcd(v,c)>1:
                    continue
                s=j*v
                for delta in [1,2,3]:
                    if (u-d)%(g*delta):
                        continue
                    l=(u-d)//(g*delta)
                    if gcd(l*delta*r*s,A)>1:
                        continue
                    i=pow(d*s,-1,c)
                    m=A*(1+l*delta*g*s*i)
                    assert m%u==0
                    m//=u
                    assert (m*u-A)%(l*delta*s)==(m*d-A)%(l*delta*r)==0
                    assert (x*pow(v,-1,c)-A*g*i)%c==0
                    trials+=1
    assert worst>=2 and same>0
    print("fibres, collisions, worst fixed-b, CRT and phases",rows,same,worst,trials)


def ratios():
    count=0
    for n,v,j,h,b in product((3,7,11),(13,19,29),(2,3,5,7),range(1,5),(1,2,4)):
        s=v*j
        c=n*s
        moment=c**2*(v*h)**2*(1+Q(v*v,c))
        main=(n*n*s*s)**4
        cost=Q(n*n*s*j,b)**3*b*moment/main
        plain=(n*n*s)**3*j**4*moment/main
        assert cost==(Q(h*h,v)+Q(h*h,n*j))/b**2
        assert plain==j*cost*b*b
        count+=1
    print("rational moment costs",count)


def finite():
    fibres()
    ratios()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(518,'CompositeRightProjectiveFibres')
