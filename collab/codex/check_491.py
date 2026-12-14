"""Hybrid coefficient and repetition tests for note 491."""
from cmath import exp,pi
from itertools import product
from math import gcd,prod
from fractions import Fraction as Q
from check_488 import divisors


def lift():
    n=0
    for A,d in product((4,6,8,9,12,18,24,25,35,36,48,64,81),range(1,21)):
        for x in range(1,2*A*d):
            if gcd(x,A*d)>1:continue
            u=A*pow(x,-1,d)-1
            g=gcd(A-x,A*d)
            assert g==gcd(u,A*d) and gcd(g,A)==1 and d%g==0
            assert ((A-x)//g-x*(u//g))%(A*d//g)==0
            n+=1
    print('shifted units',n)


def primitive_root_log(p):
    for a in range(1,p):
        t={pow(a,r,p):r for r in range(p-1)}
        if len(t)==p-1:return t
    raise ValueError(p)


def tables():
    # One nonprincipal primitive twist at every factor of the small conductor.
    primes=(3,5,7,11)
    tab={p:primitive_root_log(p) for p in primes}
    def chi(p,k,x):
        if x%p==0:return 0j
        return exp(2j*pi*(tab[p][x%p]*k%(p-1))/(p-1))
    n=m=0
    for pp in ((3,),(5,7),(3,7,11),(3,5,7,11)):
        A=2**4
        a=prod(pp)
        phi=prod(p-1 for p in pp)
        counts={r:0 for r in divisors(a)}
        keys=[]
        for k in product(*(range(p-1) for p in pp)):
            key=tuple((p,v) for p,v in zip(pp,k) if v)
            counts[prod(p for p,v in key)]+=1
            keys.append(key)
        for r,num in counts.items():
            assert num==prod(p-2 for p in pp if not r%p)
        for x in range(1,161):
            if gcd(x,a)!=1:continue
            j=x*pow(A,-1,a)%a
            s=sum(prod(chi(p,v,j) for p,v in key) for key in keys if key)
            val=(s/phi)+(1/phi-1/a)
            assert abs(val-((x%a==A%a)-1/a))<1e-12
            n+=len(keys)
            m+=1
    print('primitive lifts and centered class sums',n,m)


def repeated_moduli():
    g=((11,13,17),(19,23,29),(31,37,41))
    n=0
    for Y in (1000,1800,2700,3600,5000,7200):
        total={}
        for pp in product(*g):
            a=prod(pp)
            if not Y<=a<=4*Y:continue
            phi=prod(p-1 for p in pp)
            assert Q(1,phi)-Q(1,a)<=Q(6,a*11)
            for d in divisors(a):
                if d==1:continue
                total[d]=total.get(d,Q(0))+Q(1,phi)
        for d,c in total.items():
            assert d>=11 and c<=Q(8,d)
            n+=1
    print('combined small conductors',n)


def contraction():
    n=0
    for p in (3,5,7,11,13):
        u,v=primitive_root_log(p),primitive_root_log(17)
        N=p*17
        # Distinct products over a full common period.
        keys=list(product(range(16),range(p-1)))
        roots=[exp(2j*pi*j/(16*(p-1))) for j in range(16*(p-1))]
        for i,j in keys:
            vals=[roots[((p-1)*i*v[x%17]+16*j*u[x%p])%len(roots)]
                  for x in range(N) if gcd(x,N)==1]
            assert abs(sum(vals)-(len(roots) if (i,j)==(0,0) else 0))<5e-12
            n+=1
    print('complete Gram differences',n)


def finite():
    lift()
    tables()
    repeated_moduli()
    contraction()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(491,'HybridOutputCoefficients')
