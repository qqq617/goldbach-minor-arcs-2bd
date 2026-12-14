"""Sample counts in preassigned classes and Fourier selection of a positive row."""
from math import gcd,pi
from cmath import exp
from fractions import Fraction as Q
from itertools import product


def e(x):
    return exp(2j*pi*x)


def finite():
    total=subset=retained=0
    N,S=89,61
    for g in range(1,22):
        B=[b for b in range(g) if gcd(b,g)==1][::3]
        count=0
        for u in range(N,2*N):
            for r in range(S,2*S):
                if gcd(r*u,g)>1:
                    continue
                b=pow(r,-1,g)
                for d in range(u-g,N-1,-g):
                    if gcd(u*r,d)>1:
                        continue
                    y=(d-u*r*b)//g
                    assert (g*y+u*r*b)==d
                    assert y==-((u-d)//g)-u*((r*b-1)//g)
                    total+=1
                    if b in B:
                        count+=1
                    if b in B and y%7:
                        retained+=1
        assert count<=N*((N+g-1)//g)*len(B)*((S+g-1)//g)
        subset+=count
    err=0.
    test=0
    for g in range(1,81):
        row=[abs(e(b*b/(3*g))+.7*e((b-3)/17))**2 for b in range(g)]
        co=[sum(row[b]*e(-h*b/g) for b in range(g))/g for h in range(g)]
        for B in (2,5,8):
            J=[h for h in range(g) if g//gcd(g,h)<=B]
            assert len(J)<=B*sum(g%d==0 for d in range(1,g+1))
            for b in range(g):
                error=sum(co[h]*e(b*h/g) for h in J)
                assert abs(error)<=len(J)*co[0].real+1.e-9
                rest=sum(co[h]*e(b*h/g) for h in range(g) if h not in J)
                err=max(err,abs(rest+error-row[b]))
                test+=1
    assert err<1.e-9
    print('samples, preset, subselected, projectors, error',total,subset,retained,test,err)
    for n,s,q in product((409900,410100),(199815,200060),(562400,562500)):
        f=n+s-q
        h=n+s+q-1000000
        assert n+q<1000000 and 3*(n+s)<2000000 and f<149950
        assert Q(h-s,2)+Q(28,100)*f<=-Q(2047,10)
        assert h-s+27000<=-155
    print('corners',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(551,'CountingBeforeTheResidueAverage')
