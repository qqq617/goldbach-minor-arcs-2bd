"""Check a marked left prime with a factor of the first right label."""
from itertools import product
from math import gcd
from fractions import Fraction as Q


def samples():
    rows=overlap=cross=delta0=0
    for p,d0,c0,r,r2,w1,w2 in product(
            [11,13,17],[19,23,29],[337,359,373,389,397],
            [5,7],[5,7],range(1,26),range(1,26)):
        u=d0*p
        if c0<=u:continue
        t1,t2=r*w1,r2*w2
        z=gcd(t1,t2)
        if z>=min(r,r2) or (c0-u)%z:continue
        assert w1%z==w2%z==0
        c=c0*(t2//z)
        d=d0*(w1//z)
        s=p*r
        assert d*s==u*(t1//z)
        unit=gcd(c0,u)*gcd(c0,t1//z)*gcd(u,t2//z)==1
        assert unit==(gcd(c,d*s)==1)
        if not unit:continue
        for g in [1,2,3,4]:
            if (c0-u)%(z*g):continue
            l=(c0-u)//(z*g)
            assert p%(z*g)==c0*pow(d0,-1,z*g)%(z*g)
            assert gcd(l*z,c0*u)==1
            i=pow(d*s,-1,c)
            A=2
            m,n=divmod(A*(1+l*z*g*(t1//z)*i),c0)
            assert n==0
            assert (m*c0-A)%(l*t1)==0 and (m*u-A)%(l*t2)==0
            L=l*t1*t2//z
            assert Q(m,L)==Q(A,c0*L)+Q(A*g*i,c)
            rows+=1
            delta0+=int(z>1)
            overlap+=int(w1%r==0 or w2%r2==0)
            cross+=int(gcd(d,s)>1)
    assert min(overlap,cross,delta0)>0
    print('samples, nontrivial gcd, repeated right prime, gcd(d,s)>1',
          rows,delta0,overlap,cross)


def costs():
    rows=[]
    for x,t,o,b,e in product((14995,15005),(29995,30005),(5810,6030),
                           (49995,50000),(6245,6250)):
        f=x+t+o-b
        q=b+e
        h=2*q+f-100000
        s=x+o
        rows.append((s,f,h,x-2*f,o-f,2*f+h-s,2*h-q,
                     q+f+Q(3*s+h,2)-100000,
                     q+Q(5*f+2*s+2*h,4)-75000,7*s-25*h,q+f))
    edges=[(min(row),max(row)) for row in zip(*rows)]
    assert edges==[(20805,21035),(800,1045),(13285,13540),(12915,13395),
                   (4985,5010),(-5915,-5410),(-29670,-29170),
                   (-5105,Q(-8775,2)),(Q(-2835,4),Q(-325,2)),
                   (-191255,-186490),(57045,57290)]
    print('vertices, four largest costs in 1e-5',len(rows),
          [str(hi) for lo,hi in edges[5:9]])


def finite():
    samples()
    costs()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(530,'LeftAndRightInOneColumn')
