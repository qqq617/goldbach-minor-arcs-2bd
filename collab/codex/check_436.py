"""CRT, cusp and Poisson checks for distinct dilation primes."""
from cmath import exp
from fractions import Fraction as Q
from itertools import permutations, product
from math import gcd, pi, sqrt


def gaussian(a,b,s,t,H,n,e):
    p=b*s
    h0=(e*n*pow(a*t,-1,p))%p
    u=a*t/p
    v=e*n/(p*H)
    c=1+u*u
    lhs=0
    for j in range(-20,21):
        h=h0+j*p
        assert (a*h*t-e*n)%p==0
        h2=(a*h*t-e*n)//p
        lhs+=exp(-pi*((h/H)**2+(h2/H)**2))
    rhs=0
    J=int(10*p*sqrt(c)/H)+2
    for r in range(-J,J+1):
        w=r*H/p
        rhs+=exp(-pi*(v*v+w*w)/c+2j*pi*((r*h0%p)/p-u*v*w/c))
    err=abs(lhs-rhs*H/(p*sqrt(c)))
    assert err<3e-12
    return err


def finite():
    phases=orders=cases=canon=multi=rows=counts=axes=weights=0
    worst=0
    for (a,b),(s,t),H in product(permutations((2,3,5),2),permutations((13,17,19,23),2),(3,5)):
        p=b*s
        d0=pow(t,-1,s)
        z0=(t*d0-1)//s
        items={}
        for h,k in product(range(-H,H+1),repeat=2):
            n=a*h*t-b*k*s
            assert n not in items
            items[n]=(h,k)
            if h*k:
                assert gcd(n,s*t)==1
                rows+=1
            elif n!=0:
                axes+=1
        for e in (1,7,11):
            for r in range(-s+1,s):
                if not r:
                    continue
                d=gcd(p,r)
                q=p//d
                x=(r//d*e*pow(a*t,-1,q))%q
                l=pow(x*t,-1,q)
                z=(x*t*l-1)//q
                assert l==(a*pow(r//d*e,-1,q))%q
                assert x*l*t-q*z==1
                assert t*(q*d0-s*l)%(s*t)==0
                # product with the inverse of the matrix at s
                A=x*t*d0-s*z
                B=z-x*z0
                C=t*(q*d0-s*l)
                D=l*t-q*z0
                assert A*D-B*C==1
                assert Q(x*t,q*t)==Q(x,q)
                canon+=int(d==1)
                multi+=int(d>1)
                phases+=1
            for n in (-11,-3,-1,1,5,17):
                worst=max(worst,gaussian(a,b,s,t,H,n,e))
                cases+=1
            for M in range(1,9):
                K=Q(b*H*s,2**M)
                cnt=sum(1 for j in items if j%e==0 and K<=abs(j)<2*K)
                assert cnt<=(2*H+1)*2*(1+K/(b*s*e))
                counts+=1
            P,S=Q(b),Q(s)
            R=P*S/H
            Y=P*H*S/e
            M=S*R*e
            for conductor,T,d2 in ((P**2*S**3,M,S/M**2),(S**3,M/P**2,P**2*S/M**2),
                                    (S**2,M/(P**2*S),(H/(S*e))**2)):
                assert T==conductor/Y and d2==Y**2/((P*S)**2*conductor)
                if conductor==S**2:
                    assert d2*T==H/(S*P*e)
                else:
                    Z=Q(1) if conductor==S**3 else P
                    assert d2*T*(R*Z/P)==Z/(P*e)
                weights+=1
            assert M*M/(e*S**3)==R*R*e/S
            orders+=1
    print('unique',rows,'axes',axes,'dyadic counts',counts,'scales',weights)
    print('cosets',phases,'full',canon,'reduced',multi,'families',orders)
    print('gaussian',cases,'max',format(worst,'.3g'))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(436,'DilatedDifference')
