"""Exact billing of both dilations and the complete resonant numerator set in 427."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,prod, factorial


def reflected():
    check=0
    for a,d0,e0 in product((3,4,7,8,15),(2,3,5),(2,4,5)):
        X=a*d0*e0
        nmax=4*X+1
        f={n:n**2%11-5 for n in range(1,2*X) if n%3}
        T={m:(m%7-2)*(m%5-3) for m in range(1,2*X) if m%2}
        coeff=Counter()
        for d,e in product(range(d0,d0*2),range(e0,e0*2)):
            coeff[d*e]+=(d%4-1)*(e%3-1)
        answers=[sum(f[n]*T.get(a*l-n,0)*c for n in f) for l,c in coeff.items()]
        # Constant coefficient in the group algebra.  This order precludes wrap-around.
        conv=Counter()
        for n in f:
            for m in T:
                conv[(n+m)%nmax]+=f[n]*T[m]
        assert sum(answers)==sum(v*conv[(l*a)%nmax] for l,v in coeff.items())
        check+=1
    print("reflected convolutions in the group algebra",check)


def resonant():
    cnt=0
    for A,q in product((3,6,10,21),(1,2,3,4,5,8,11)):
        Q=A*q
        mmax=4*Q+7
        b=[(n*n%13-5)*(n%5-1) for n in range(mmax)]
        sums=[sum(b[i::Q]) for i in range(Q)]
        assert Q*sum(c*c for c in sums)==sum(
            Q*b[n]*b[m] for n in range(mmax) for m in range(n%Q,mmax,Q))
        for a in range(Q):
            for sign in (-1,1):
                D=F(135,2)
                E=F(77)
                P=F(11)
                X=A*D*E
                h=sign*F(1,q*int(D*E/P))
                x=(F(a,q)+h)/A
                assert abs(x-F(a,Q))<=2*P/(q*X)
                cnt+=1
    print("resonant ends, including unreduced numerators",cnt)


def spacing():
    count=0
    for q in range(2,39):
        for a in range(q):
            if gcd(a,q)>1:
                continue
            for δ in [F(-1),F(-1,7),F(1,2),F(1)]:
                x=F(a,q)+δ/q**2
                for j in range(1,q//2+1):
                    y=(x*j)%1
                    assert min(y,1-y)>=F(1,2*q)
                    count+=1
    print("separation tests",count)
    for D,E in product(range(2,40),range(2,20)):
        for q in range(1,20):
            assert (1+F(E,q))*F(D+q,D*E)==F(1,D)+F(1,E)+F(1,q)+F(q,D*E)


def banks():
    groups=[(2,3,5),(7,11),(13,17,19)]
    count=0
    for mult in product(range(1,4),repeat=3):
        slots=[group for group,num in zip(groups,mult) for _ in range(num)]
        weights=Counter()
        for row in product(*slots):
            weights[prod(row)]+=1
        assert max(weights.values())<=prod(factorial(k) for k in mult)
        count+=sum(weights.values())
    print("ordered label lists with repetition",count)


def finite():
    reflected()
    resonant()
    spacing()
    banks()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(427,'ReflectedDilations')
