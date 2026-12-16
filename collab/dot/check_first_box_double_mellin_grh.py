"""Finite Gauss/Mellin cube, gcd grouping and arithmetic endpoints."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, sqrt
from cmath import exp, pi


def genlog(p,prim):
    return {pow(prim,j,p):j for j in range(p-1)}


def mul(A,B,L):
    C=Counter()
    for (a,x),(b,y) in product(A.items(),B.items()):
        C[(a+b)%L]+=x*y
    return C


def check():
    p,q=5,7
    Q=p*q
    U=[x for x in range(Q) if gcd(x,Q)==1]
    lp,lq=genlog(p,2),genlog(q,3)
    L=lcm(Q,p-1,q-1)
    S=L//Q
    cubes=0
    for i,j in product(range(p-1),range(q-1)):
        def power(x):
            return i*lp[x%p]*(L//(p-1))+j*lq[x%q]*(L//(q-1))
        tau=Counter((S*x+power(x))%L for x in U)
        cube=mul(mul(tau,tau,L),tau,L)
        direct=Counter((S*(u+v+x*pow(u*v,-1,Q))+power(x))%L for u,v,x in product(U,repeat=3))
        assert cube==direct
        mag=abs(sum(v*exp(2j*pi*k/L) for k,v in tau.items()))
        expected=(sqrt(p) if i else 1)*(sqrt(q) if j else 1)
        assert abs(mag-expected)<1e-9
        cubes+=1
    grouped=0
    for g,h,B in product(range(1,14),range(-20,23),(35,77)):
        if gcd(g,B)!=1:
            continue
        b=gcd(h,g)
        m=g//b
        if m==1:
            p2=F(0)
        else:
            hp=h//b
            assert gcd(hp,m)==1
            p2=F(hp*pow(B,-1,m),m)
        p1=F(0) if g==1 else F(h*pow(B,-1,g),g)
        assert (p1-p2).denominator==1
        grouped+=1
    d=11
    logs=genlog(d,2)
    aa=[-2,-1,1,2]
    coeff=[2,-1,1,3]
    for i in range(1,d-1):
        def chi(v):
            return 0 if v%d==0 else exp(2j*pi*i*logs[v%d]/(d-1))
        t,s=13,17
        z=sum(v*w*chi(a*t-b*s) for (a,v),(b,w) in product(zip(aa,coeff),repeat=2))
        assert abs(z)<=sqrt(d)*sum(v*v for v in coeff)+1e-8
    R=303000
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f,h=z+s-q,z+s+q-1000000
        assert 2*h+F(f,2)-2*z-3*s<=-1161170
        assert h+F(R-3*z,2)<=-130790
        assert F(3*z+R,2)-1000000<=-413425
    print(cubes,"exact Mellin cubes;",grouped,"signed gcd groupings; 8 corners")


if __name__=="__main__":
    check()

