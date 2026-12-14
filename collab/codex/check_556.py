from itertools import product
from math import gcd
from check_555 import tent,wave,bands


def reduced(n):
    return [i for i in range(n) if gcd(i,n)==1]


def from_bands(B):
    L=max(B)
    ret={}
    for d in range(L,0,-1):
        ret[d]=d*(B[d]-sum(ret[i]/i for i in range(2*d,L+1,d)))
    assert max(abs(w-bands(ret)[d]) for d,w in B.items())<1.e-12
    return ret


def farg(j,n,Z):
    j=j%n
    return tent(min(j,n-j),n,Z)


def finite():
    primes=(7,11,13,17)
    W={s:{a:a+1j*(s%4) for a in (-2,-1,1,2)} for s in primes}
    U={r:(.1+(r%4))/r for r in range(1,18)}
    L={p:(1+.5*(p%3))/p for p in range(1,18)}
    table=(from_bands(U),from_bands(L))
    assert all(min(t.values())<0 for t in table)
    Z=80
    records=count=bads=0
    maxerr=0.
    for A in (6,16,60):
        for r,p in product(U,L):
            rp=r*p
            assert 3*rp<2*Z*min(primes)
            raw=square=diag=0j
            hits=0
            for x,y in product(reduced(r),reduced(p)):
                weight=farg(x*p-y*r,rp,Z)
                if weight:
                    hits+=1
                    bads+=int(A*x%r==0)
                    T=[sum(w*wave(A*x*a*pow(s,-1,r),r) for a,w in W[s].items())
                       for s in primes if r%s]
                    square+=weight*abs(sum(T))**2
                    diag+=weight*sum(abs(t)**2 for t in T)
                for s,t in product(primes,repeat=2):
                    if s==t:
                        continue
                    val=farg(s*t*x*p-y*r,rp,Z)
                    if val:
                        assert gcd(r,s*t)==1
                        raw+=val*sum(w*z.conjugate()*wave(A*(a*t-b*s)*x,r)
                                     for a,w in W[s].items() for b,z in W[t].items())
            assert Z*hits<=3*rp
            maxerr=max(maxerr,abs(Z*U[r]*L[p]*(square-diag-raw)))
            records+=1
            count+=hits
    print('blocks, points, Ax=0, max error',records,count,bads,maxerr)
    assert maxerr<1.e-8 and bads>0
    actual=0
    for u,r,d,g in product((11,13),(17,19),(7,23),range(1,7)):
        c=u*r
        x=g*pow(d,-1,c)%c
        t=(d*x-g)//c
        assert x*d-c*t==g and gcd(c,x)==gcd(t,d)==1
        actual+=1
    print('neighbors',actual)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(556,'PositiveWeightsOnReducedFractions')
