"""Integer and rational checks of 465, using integer logarithms for lengths."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def phases():
    n=good=single=short=0
    for s,a,b,d,u,r,v,C in product((11,13),(3,5),(1,5,7),(1,2,5),
                                   (1,2,3,7),(-7,-2,1,2,3),(1,2,3),range(1,116)):
        if a==b or gcd(v*r,b*s)>1 or C%(s*s)==0:continue
        drop=gcd(b,d*u)
        p=b*s//drop
        W=C//gcd(C,p)
        if gcd(p,W)>1:continue
        w=(a*(d*u//drop)*pow(v*r,-1,p))%p
        z=pow(w*W,-1,p)
        assert (z-v*r*pow(a*(d*u//drop)*W,-1,p))%p==0
        k=s//gcd(s,C)
        D=(b//drop)**2//gcd(b//drop,C)
        assert p*p*W==D*s*k*C
        assert Q(w,p)==Q((a*d*u*pow(v*r,-1,b*s))%(b*s),b*s)
        good+=int(D==b*b and b>1)
        single+=int(D==b and b>1)
        short+=int(D==1)
        n+=1
    print('transformed denominators',n,'external',good,'simple',single,'reduced',short)


def finite():
    phases()
    n=ln=0
    theta=Q(7,64)
    for s in (32,64,96,128):
        for p in range(0,s//8+1,2):
            t=3*Q(p,2)+Q(s,4)
            cut=int(Q(s,4)-Q(p,2))
            for r in (0,(3*s-6*p)//4):
                for y in (s+2*p,2*s):
                    for u in (cut,(cut+s)//2,s):
                        assert max(p+r-s,s-3*u,p+r-2*u,2*p+r-2*u)<=t
                        assert max(2*p+s-y,3*p+r+u-y,2*p+2*s-y-2*u,
                                   3*p+s+r-y-u)<=2*s-y
                        ln+=1
                    for u in (0,cut):
                        assert max(2*p+r-s,4*p+r+2*u-s-(1-2*theta)*s,
                                   2*p+u,2*theta*(2*p+s))<=t
                        n+=1
    print('large divisors',ln,'small divisors',n)
    cases=0
    for x,y,s,b1,b2,u,Omega,k,d in product((20,40),(16,42),(10,12),(1,2),(1,3),
                                          (1,7),(Q(1,3),Q(4)),(1,2),(1,3,9)):
        D0=6*k
        Z=Q(x*y,s*D0)*Omega
        Dstar=D0//k
        I=Q(x,b1*u)
        T=Q(y,b2*u)
        IM=Z/I
        M=d*s*k*Z/T
        assert M==Q(d*x*b2*u,Dstar)*Omega
        assert IM*M/Z==Q(d*b1*b2*u*u,Dstar)*Omega
        assert d*s/M==Q(Dstar*s,x*b2*u)/Omega
        cases+=1
    print('dual length identities',cases)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(465,'SwitchedDilationBounds')
