from collections import Counter
from cmath import exp as cexp
from itertools import product
from math import exp, gcd, pi


def wave(a,c):
    return cexp(2j*pi*((a%c)/c))


def f(x):
    return x*x*exp(-pi*x*x)


def dual(x):
    return (1/(2*pi)-x*x)*exp(-pi*x*x)


def finite():
    primes=(5,7,11,13)
    cols=[(s,a,(a+3j)*(.5-1j/s)) for s in primes for a in (-2,-1,1,2)]
    C,D,Y=20,9,2.6
    cs=range(C,2*C+1)
    ds=range(D,2*D+1)
    rows=Counter()
    err=0.
    for A in (6,24,32,54):
        lhs=rhs=twin=fixed=0j
        E=Counter()
        for d,i in product(ds,range(-24,25)):
            if i:
                E[d*i]+=dual(i/Y)
        def div(n):
            assert n
            return sum(c/C for c in cs if n%c==0)
        for c in cs:
            for x in range(c):
                T=Counter()
                for s,a,w in cols:
                    if c%s:
                        T[s]+=w*wave(A*x*a*pow(s,-1,c),c)
                for d in ds:
                    sol=[g for g in range(-160,161) if (g-x*d)%c==0]
                    val=sum(f(g*Y/c) for g in sol)
                    check=sum(dual(i/Y)*wave(x*d*i,c) for i in range(-24,25))/Y
                    err=max(err,abs(check-val))
                    lhs+=val*abs(sum(T.values()))**2
                    twin+=val*sum(abs(t)**2 for t in T.values())
                    rows['solutions']+=len(sol)
                    rows['nonunit']+=int(gcd(c,A*d)>1 and val>1.e-9)
                    rows['Ax=0']+=int(A*x%c==0 and val>1.e-9)
        for (s,a,w),(t,b,z) in product(cols,repeat=2):
            if s==t:
                continue
            k=a*t-b*s
            Q=s*t
            assert gcd(A*k,Q)==1
            rhs+=w*z.conjugate()*sum(weight*div(A*k+Q*v) for v,weight in E.items())
            fixed+=w*z.conjugate()*dual(0)*len(ds)*div(A*k)
        err=max(err,abs(lhs-twin-C/Y*(rhs+fixed)))
    assert err<1.e-7
    print('sample',dict(rows),'absolute error',err)
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        l=z+s-q
        h=z+s+q-1000000
        assert 118000+l+h-s<=-1320
        assert 118000+l+2*h-z-s<=-138535
        assert 2*h-s-3*2000<=-715
    N,S,F,H,K=2900,3000,275,1525,1180
    C,D,Y=N+S,N+K,N+S-K-F
    assert (C,D,Y,D+Y,D+Y+2*S,D+Y+2*S-C)==(5900,4080,4445,8525,14525,8625)
    print('center, target, gap',2*N+3*S-F,2*H)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(554,'CompletingEverySolutionOfTheCongruence')
