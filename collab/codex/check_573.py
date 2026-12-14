"""All moduli, including repeated factors, and comparison of even moment exponents."""
from collections import defaultdict
from cmath import exp
from math import gcd,pi
from itertools import product
from fractions import Fraction as F


def finite():
    N=0
    K=0
    top=0
    err=0.
    for c in range(1,25):
        for x in range(c):
            if gcd(c,x)!=1:
                continue
            A=[]
            P=[]
            for S,H in ((6,3),(10,4),(15,6)):
                h0=0j
                r=defaultdict(complex)
                for s in range(S,2*S+1):
                    if gcd(s,c)>1:
                        continue
                    for h in range(-H,H+1):
                        if h==0:
                            continue
                        a=gcd(h,s)
                        b=h//a
                        v=s//a
                        assert gcd(v,b)==1
                        term=h*x*pow(s,-1,c)
                        assert (term-b*x*pow(v,-1,c))%c==0
                        weight=complex(s-h,h*h-3*s)/S**2
                        h0+=weight*exp(2j*pi*(term%c)/c)
                        for i in range(2):
                            y=x+i*c
                            phase=(-c*b*y*pow(c,-1,v)+b*y)
                            assert (phase-v*term)%(c*v)==0
                            r[i,a]+=weight*exp(2j*pi*(phase%(c*v))/(c*v))
                            K+=1
                        N+=1
                A.append(h0)
                P.append([sum(z for (j,a),z in r.items() if j==i) for i in range(2)])
            for i in range(2):
                err=max(err,abs(A[0]*A[1]*A[2]-P[0][i]*P[1][i]*P[2][i]))
            top+=1
    assert err<1e-10
    def powers(m,z,s,h):
        return m*h-(m-1)*s,(m-2)*s+(m+1)*h-2*z
    assert powers(2,29000,30000,15250)==(500,-12250)
    assert powers(3,29000,30000,15250)==(-14250,33000)
    for z,s,h in product((28995,29005),(29989,30019),(15224,15274)):
        assert powers(2,z,s,h)[0]>0 and powers(2,z,s,h)[1]<0
        for m in range(3,101):
            assert powers(m,z,s,h)[1]>=32800
    print('directions, cancellations, lift phases, product error',top,N,K,err)
    print('minimum m=3 second exponent',
          F(powers(3,29005,29989,15224)[1],100000))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(573,'EvenMomentsForIntegerDenominators')
