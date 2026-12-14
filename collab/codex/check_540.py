"""Reflection of an ordered pair on an index-Ar sublattice."""
from check_514 import kernel
from check_520 import ray
from math import ceil, fsum, gcd, hypot, pi, exp
from itertools import product


def w(x):
    t=pi*x*x
    return (2*t-1)*exp(-t)


def finite():
    pairs=points=0
    err=bad=0.
    for A,d,r,l in product((10,18,20),(3,5),(7,11),(1,2)):
        if gcd(d*r,A)>1:
            continue
        n=-A*pow(l*r,-1,d)%d
        b=(A+l*r*n)//d
        s,t=3,13
        if gcd(A*r,s*t)>1:
            continue
        q,K=kernel((s,t))
        for F in (1.6,3.1):
            def theta(T,U):
                nonlocal points
                out=[]
                for m in range(-ceil(5*T),ceil(5*T)+1):
                    for g in range(-ceil(5*U),ceil(5*U)+1):
                        x=hypot(m/T,g/U)
                        if x>=5:
                            continue
                        c=r*(d*m+l*g)
                        X=m*r*n+g*b
                        out.append(w(x)*K(c,X))
                        points+=1
                return fsum(out)
            x=theta(1,F)
            y=theta(q/F,q)
            err=max(err,abs(x+F/q*y))
            bad=max(bad,abs(x+F/q*theta(q,q/F)))
            pairs+=1
    assert err<1e-8 and bad>.001
    print('ordered tests and weighted positions',pairs,points)
    print('sign error, unswapped axes error',err,bad)
    for f in range(1,101):
        assert all(w(hypot(1,g/f))>0 for g in range(-3*f,3*f+1))
        t=fsum(w(g/f) for g in range(1,6*f+1))
        assert 0<t<.51 and abs(t-ray(1/f))<1e-11
    print('axial signs',100)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(540,'SignedWindowOnTheRetainedLines')
