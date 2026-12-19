"""Finite original right switch/measure identities, not a BV or sign proof."""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import product
from functools import lru_cache


@lru_cache(None)
def divs(n):
    return tuple(d for d in range(1,n+1) if n%d==0)


@lru_cache(None)
def phi(n):
    return sum(gcd(x,n)==1 for x in range(n))


@lru_cache(None)
def mu(n):
    p,x,k=2,n,0
    while p*p<=x:
        if x%p==0:
            x//=p
            k+=1
            if x%p==0:
                return 0
        p+=1
    return (-1)**(k+(x>1))


def finite_checks():
    tor=har=rows=sv=sh=nonunit=0
    for j,v in product(range(1,25),range(1,35)):
        # In particular, j and v need not be coprime.
        r=sum(F(mu(a)**2,phi(a)) for a in divs(v) if gcd(a,j)==1)
        assert F(1,phi(j*v))==r/(phi(j)*v)
        tor+=1
    for J,d in product(range(1,26),range(1,26)):
        lh=sum(F(1,lcm(j,d)) for j in range(1,J+1))
        rh=(sum(F(phi(a),a)*sum(F(1,k) for k in range(1,J//a+1))
                for a in divs(d))/d)
        assert lh==rh
        har+=1
    for A,j,v in product(range(16,48,2),range(1,9),range(1,20)):
        if gcd(j,A)>1:
            continue
        g=gcd(A,v)
        for w in range(1,(A-1)//v+1):
            n=v*w
            z=A-n
            if gcd(n,A)==1:
                direct={(c,z//(j*c)) for c in range(1,12) if z%(j*c)==0}
                switched={(z//(j*t),t) for t in range(1,z+1)
                          if z%(j*t)==0 and z//(j*t)<12}
                assert direct==switched
                assert all(gcd(j*c,A)==gcd(j*t,A)==1 for c,t in direct)
                sv+=1
            if z%(j*g):
                continue
            if gcd(v,j)>1:
                assert not any(z%(j*c)==0 for c in range(1,12)
                               if gcd(j*c,A)==1)
                continue
            y=z//(j*g)
            q=v//g
            if q>1:
                assert gcd(A//g,q)==1
                assert (j*y-(A//g))%q==0
            for c in range(1,12):
                if gcd(j*c,A)!=1:
                    continue
                assert (z%(j*c)==0)==(y%c==0)
                rows+=1
                sh+=gcd(c,j)>1
                nonunit+=g>1
    return tor,har,rows,sv,sh,nonunit


def corner_checks():
    qlo,qhi=F(".562400"),F(".562500")
    jmax,emax=F(".002620"),F(".004000")
    N=(F(".409900"),F(".410100"))
    M=(1-N[1],1-N[0])
    Z=(F(".289950"),F(".290050"))
    T=(F(".299950"),F(".300050"))
    cmin=qlo-jmax
    assert cmin==F(".559780")
    assert F(".484900")<F(13,15)*cmin
    assert M[0]>qhi
    assert M[1]<F(2,3)*(1-jmax)
    assert N[1]<F(2,3)*(1-jmax)
    vals=[]
    for q,j,e,n,z,b in product((qlo,qhi),(F(0),jmax),(F(0),emax),N,Z,T):
        Q=1-q+j+e
        H=Q-n
        assert H<z and b<Q
        vals.append((Q,H,Q+2*H-b-2*z,z+3*H-Q-b))
    maxs=tuple(max(a[i] for a in vals) for i in range(4))
    assert maxs==(F(".444220"),F(".034320"),F("-.366990"),F("-.351160"))
    assert F(".440220")==1-qlo+jmax
    assert F(".440220")+F(".5")<1
    return len(vals),tuple(float(x) for x in maxs)


if __name__=="__main__":
    print("phi products, j harmonic sums, divisibility, switches, shared j, nonunit left",finite_checks())
    print("exact original-prime corners",corner_checks())
