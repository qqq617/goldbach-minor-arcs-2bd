"""Triangular kernel and reduction modulo an arbitrary factor of c."""
from math import gcd,pi
from cmath import exp
from itertools import product


def e(x,q):
    return exp(2j*pi*(x%q)/q)


def finite():
    A=42
    J=3
    S=(17,19,23,29)
    Q=17*19*23*29
    H=(-2,-1,1,2)
    b=lambda s,a: ((s%3)+a*1j)/5
    rows=hit=mixed=zero=0
    err=0.
    for u in range(8,16):
        us=[i for i in range(u) if gcd(u,i)==1]
        def fejer(y):
            return abs(sum(e(h*y,u) for h in range(J))/J)**2
        for x in range(u):
            d=sum((J-abs(h))*e(h*x,u)/J**2 for h in range(1-J,J))
            err=max(err,abs(d-fejer(x)))
        assert sum(fejer(A*x) for x in us)<=u/J+gcd(u,A)+1e-12
        for r in range(14,25):
            c=u*r
            real=0j
            block=0j
            mixed+=int(gcd(u,r)>1)
            zero+=int(gcd(u,A)>1)
            table=[e(x,c) for x in range(c)]
            for X in range(c):
                if gcd(X,u)>1:continue
                val=fejer(A*pow(X,-1,u))
                for s in S:
                    if c%s==0: val=0; break
                    val*=sum(b(s,a)*table[a*X*pow(s,-1,c)%c] for a in H)
                real+=val
                rows+=1
            for v in product(H,repeat=4):
                k=sum(a*(Q//s) for s,a in zip(S,v))
                assert gcd(k,Q)==1
                if k%r:continue
                hit+=1
                t=k//r
                coeff=1
                for a,s in zip(v,S):
                    coeff*=b(s,a)
                for h in range(1-J,J):
                    K=sum(e(t*pow(Q,-1,u)*x+A*h*pow(x,-1,u),u) for x in us)
                    block+=r*coeff*(J-abs(h))*K/J**2
            err=max(err,abs(real-block))
    assert mixed and zero and err<1e-8
    print('positions, hits, noncoprime modulus pairs, nonunit targets, max error',
          rows,hit,mixed,zero,err)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(586,'FejerRowsWithCompositeModuli')
