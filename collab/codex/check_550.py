"""Offsets on the g progressions, the two Fourier signs, and the spectral costs."""
from cmath import exp
from math import gcd,pi
from itertools import product
from fractions import Fraction as Q


def e(r):
    return exp(2j*pi*r)


def finite():
    nh=nd=nm=0
    for u,r in product((11,13,17),(7,19)):
        c=u*r
        for g in range(1,8):
            if gcd(c,g)>1:
                continue
            b=pow(r,-1,g)
            for l in range(1,20):
                d=u-l*g
                if gcd(d,c)>1:
                    continue
                assert (d-c*b)%g==0
                y=(d-c*b)//g
                assert (g*pow(d,-1,c)-pow(y,-1,c))%c==0
                nh+=1
    worst=0
    for c,g,A in product((11,26,33),(2,3,5),(30,42)):
        units=[a for a in range(c) if gcd(a,c)==1]
        J=4
        coef={j:1-abs(j)/J for j in range(1-J,J)}
        sset=[p for p in (7,13,17,19) if gcd(p,c*A)==1]
        weights={(p,h):e(p*h/31)*(1+.2*h) for p in sset for h in (-2,-1,1,2)}
        vals={y:sum(z*e((A*h*pow(p*y,-1,c)%c)/c) for (p,h),z in weights.items())
              for y in units}
        K={(a,j):sum(e(((a*pow(y,-1,c)+j*y)%c)/c) for y in units)
              for a in range(c) for j in coef}
        mode={j:[0j]*3 for j in coef}
        for (s,h),w in weights.items():
            for (t,h2),v in weights.items():
                if s==t:
                    k=h-h2
                    m=s
                    typ=int(k!=0)
                else:
                    k=h*t-h2*s
                    m=s*t
                    assert k!=0
                    typ=2
                for j in coef:
                    mode[j][typ]+=w*v.conjugate()*K[A*k*pow(m,-1,c)%c,j]
                    nd+=1
        for b in (1,-2,Q(5,7),Q(-3,8)):
            left=sum(abs(z)**2*sum(t*e(j*(float(b)/g+y/c)) for j,t in coef.items())
                     for y,z in vals.items())
            right=sum(t*e(j*float(b)/g)*sum(mode[j]) for j,t in coef.items())
            worst=max(worst,abs(left-right))
            nm+=1
    assert worst<1.e-8
    print('shifts, complete terms, reconstructions, error',nh,nd,nm,worst)
    for n,s,q in product((409900,410100),(199815,200060),(562400,562500)):
        f=n+s-q
        h=n+s+q-1000000
        assert 47215<=f<=47760 and 172115<=h<=172660 and 4*f<s and 11*s<17*h
        X=h+Q(f+s,2)-n+250000-s
        Y=Q(3*h+f,2)-n-s+250000-Q(s,2)+Q(f+h,2)
        assert h-s<=-27155 and 2*h-n-s<=-264395
        assert X<=-63145 and Y<=-Q(133085,2) and X+Q(f,2)<=-39265
    print('corners',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(550,'TheResidueOfTheSecondRightPrime')
