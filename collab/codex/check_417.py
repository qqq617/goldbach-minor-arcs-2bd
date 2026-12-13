"""Finite arithmetic for 417. No spectral estimates are tested here."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm
from check_416 import exps


def phi(n):
    return sum(gcd(k,n)==1 for k in range(n))


def periods(counts):
    # The rows include nonunits l, repeated prime powers and t1,t2 sharing l.
    for A,l,t1,t2 in product([6,10,12,14,20,22],range(1,10),[1,2,3,4,5,7,9],[1,2,3,4,5,7,9]):
        if gcd(A,t1*t2)>1:
            continue
        j,L = l*gcd(t1,t2), l*lcm(t1,t2)
        P1,P2 = phi(l*t1), phi(l*t2)
        assert P1*P2 == phi(j)*phi(L)
        cum = Counter()
        for m in range(L):
            units = [b for b in range(l) if gcd(b,l)==1 and (b*m-A)%l==0]
            for b in units:
                cum['cc'] += gcd(m,t1*t2)==1
                for i,t in enumerate([t1,t2]):
                    if gcd(m,[t2,t1][i])==1:
                        for u in range(b,j,l):
                            if gcd(u,l*t)==1 and (u*m-A)%(l*t)==0:
                                cum[i,u] += 1
        assert cum['cc'] == phi(L)
        for i,t in enumerate([t1,t2]):
            for u in range(j):
                if gcd(u,l*t)==1:
                    assert cum[i,u]*phi(j)==[P2,P1][i]
                    counts['mixed'] += 1
        for u,v in product([1,5,7,11,13,17,19,23,35],repeat=2):
            if gcd(u,l*t1)*gcd(v,l*t2)>1:
                continue
            ok = sum((u*m-A)%(l*t1)==(v*m-A)%(l*t2)==0 and u%l==v%l for m in range(L))
            assert ok == ((u-v)%j==0)
            counts['true'] += 1
        counts['periods'] += 1
        counts['shared'] += gcd(l,t1*t2)>1
        counts['nonunit'] += gcd(A,l)>1


def inverse(counts):
    for A,u,v,t1,t2 in product([10,12,14,18], [11,13,17,19,35,55,77], [1,5,7,11,13,25,35], [1,3,5,7,9,15,25], [1,3,5,7,9,15,25]):
        if gcd(t1*t2*u*v,A)>1 or v>=u or gcd(u,v)>1:
            continue
        delta=gcd(t1,t2)
        r1,r2=t1//delta,t2//delta
        if (u-v)%delta or gcd(u*r2,v*r1)>1:
            continue
        i=pow(v*r1,-1,u*r2)
        for l in range(1,(u-v)//delta+1):
            if (u-v)%(l*delta):
                continue
            g=(u-v)//(l*delta)
            L=l*delta*r1*r2
            m,rem=divmod(A*(1+l*delta*g*r1*i),u)
            assert rem==0 and (m*u-A)%(l*t1)==(m*v-A)%(l*t2)==0
            assert (Q(m,L)-Q(A,u*L)-Q(A*g*i,u*r2)).denominator==1
            counts['phase']+=1
            counts['cross']+=gcd(u,r2)>1 or gcd(v,r1)>1
            counts['common']+=gcd(delta,r1*r2)>1


def finite():
    counts=Counter()
    periods(counts)
    inverse(counts)
    for f,h,q,diag,zero,_,_,E,mix,gap in exps():
        s=h+gap
        assert f>=Q('.00015') and Q('.529')<=q<=Q('.6015')
        assert diag<=Q('-.0002') and 2*f+h-s==diag and 2*q+f-1==h
        assert E==q+5*f/4+s/2-Q('.75') and E<=Q('-.0002')
        assert q+f+3*s/2+max(0,(10*s-27*h)/134,(20*s-67*h)/134)<=Q('.9998')
        assert zero < Q('-.1615') and mix < Q('-.07')
        assert 3*q+13*f/4-Q('1.75')-s/2<Q('-.0173')
        counts['416']+=1
    assert counts['416']==64 and min(counts.values())>0
    print(counts)


if __name__ == '__main__':
    from check_296 import run_lean
    finite()
    run_lean(417,'MarkedShortProduct')
