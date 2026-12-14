"""One complete pair of prime columns, allowing singular i."""
from math import gcd, pi
from cmath import exp
from itertools import product


def table(q):
    return [exp(2j*pi*j/q) for j in range(q)]


def finite():
    count=zero=shared=0
    worst=0.
    for A,l,r,d in ((42,2,25,3),(40,3,7,-11),(63,2,11,9),(44,4,9,7)):
        p=l*r
        b=A*pow(d,-1,p)%p-p
        n=(d*b-A)//p
        for s,t in ((5,7),(5,13),(7,11),(11,13)):
            q=s*t
            if gcd(q,A*p)>1:
                continue
            E=table(q)
            G=[(x,pow(x,-1,q)) for x in range(q) if gcd(x,q)==1]
            y=pow(p,-1,q)
            z=(1-p*y)//q
            def col(a,h,i):
                terms=table(a)
                return sum(terms[(i*g-h*(r*n+g*b)*pow(r*(d+g*l),-1,a))%a]
                       for g in range(a) if (d+g*l)%a)
            for h,j,i in product((-2,1,2),(-1,1,2),range(-q//2,q//2)):
                k=h*t-j*s
                assert gcd(q,k)==1
                c=col(s,h,i*pow(t,-1,s))*col(t,j,-i*pow(s,-1,t)).conjugate()
                K=sum(E[((i*r*x+A*k*u)*y)%q] for x,u in G)
                m=i*r*d+k*b
                rhs=K*E[-m*y%q]
                assert (-m*y*p)==m*z*q-m
                worst=max(worst,abs(c-rhs))
                zero+=i==0
                shared+=gcd(i,q)>1
                count+=1
    assert count>0 and worst<1e-9 and shared>zero>0
    print('product, zero and nonunit modes, error',count,zero,shared,worst)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(545,'TheTwoCompletedPrimeColumns')
