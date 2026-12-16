#!/usr/bin/env python3
from cmath import exp,pi
from fractions import Fraction as F
from itertools import product
from math import gcd

def E(x,m):return exp(2j*pi*(x%m)/m)

def gram_test(u,p,q):
    Q=p*q
    root={7:3,11:2}[u]
    log={pow(root,i,u):i for i in range(u-1)}
    chi=lambda k,x:E(k*log[x%u],u-1) if x%u else 0
    nu={1:2,-2:1}
    A=3; eta=-1; g=2; n=1
    def U(x):
        return sum(w*E(-A*x*pow(l,-1,u),u) for l,w in nu.items())+sum(nu.values())/(u-1) if x%u else 0
    def Z(d,x):
        if gcd(d,Q)!=1:return 0j
        return E(x*pow(d,-1,p),p)*(E(x*pow(d,-1,q),q)+E(-x*pow(d,-1,q),q))
    for alpha,beta in product(range(-3,8),range(-2,6)):
        full=sum(U(eta*g*n*d*pow(Q,-1,u))*Z(d,x)*E(alpha*d,u*Q)*E(beta*x,Q) for d in range(u*Q) for x in range(Q))
        lock=sum(w*((l*alpha-A*eta*g*n)%u==0)-w/(u-1) for l,w in nu.items()) if alpha*g*n%u else 0
        assert abs(full-u*Q*lock*Z(beta,-alpha*pow(u,-1,Q)))<1e-8
        coeffs=[sum(U(x)*chi(k,x).conjugate() for x in range(1,u))/(u-1) for k in range(1,u)]
        gauss=lambda k:sum(chi(k,d)*E(d,u) for d in range(1,u))
        pred=sum(coeffs[k-1]*gauss(k)*chi(k,eta*g*n)*chi(k,alpha).conjugate() for k in range(1,u))
        assert abs(pred-u*lock)<1e-8
        if alpha%u and beta:assert alpha%(u*abs(beta))
gram_test(7,5,11)
gram_test(11,5,7)
corners=list(product(map(F,['.28995','.29005']),map(F,['.29989','.300185']),map(F,['.5624','.5625'])))
e0=max(2*z+2*s+4*q-F('3.5') for z,s,q in corners)
e1=max(F('.027')+q-z-s for z,s,q in corners)
e2=max((q-s)/2-3*z/2-F('.149') for z,s,q in corners)
assert (e0,e1,e2)==(F('-.06953'),F('-.00034'),F('-.45262'))
print('two-axis centered CRT and Gauss factors verified', tuple(map(float,(e0,e1,e2))))


