"""Check projective primitive directions and the separation of a varying scale."""
from check_520 import ray,mixed
from check_514 import kernel
from math import ceil,fsum,gcd,hypot,prod,pi,exp
from cmath import exp as ce
from itertools import combinations,product


def directed(P,B,V):
    m,F=kernel(P)
    norm=max(abs(F(1,i)) for i in range(m))
    divs=sorted((prod(t),(-1)**j) for j in range(5)
                for t in combinations(P,j))
    def terms():
        for c in range(1,ceil(5*B)+1):
            if gcd(c,m)>1:
                continue
            for x in range(-ceil(5*B*V),ceil(5*B*V)+1):
                if gcd(c,x)>1:
                    continue
                y=hypot(c,x/V)/B
                if y>=5:
                    continue
                a=F(c,x)/norm
                y1=fsum(s*ray(z*y) for z,s in divs if z*y<5)
                yield a*y1,a*ray(y),y1
    v=list(terms())
    return fsum(t[0] for t in v),fsum(t[1] for t in v),min(t[2] for t in v),len(v)


def directions():
    worst=plain=neg=0.
    rows=count=0
    for primes in [(2,3,5,7),(3,5,7,11)]:
        m=prod(primes)
        for V,b in product((1.,1.8),(.48,.93,1.28)):
            C=(m/V)**.5*b
            D=m/(C*V)
            r,a,e,k=directed(primes,C,V)
            s,q,h,t=directed(primes,D,V)
            count+=1
            rows+=k+t
            worst=max(worst,abs(r+C/D*s))
            plain=max(plain,abs(a+C/D*q))
            neg=min(neg,e,h)
    assert worst<1e-9 and plain>.001 and neg<-.001
    print('four-prime pairs and nonzero rows',count,rows)
    print('Möbius and uncorrected errors, minimum signed weight',worst,plain,neg)


def separation():
    # Finite cyclic version of the common multiplier, with a smooth taper.
    N=128
    r0=6
    sums=0
    worst=0.
    maxcost=0.
    for eps,t in product((.001,.002,.004),(.03,.6,1.,2.,3.,17.)):
        def bump(a):
            a=abs(a)
            if a<=.5:
                return 1.
            if a>=.9:
                return 0.
            x=(a-.5)/.4
            return 1-x**3*(10+x*(-15+6*x))
        z=eps/r0
        vals=[]
        for j in range(-N//2,N//2):
            u=exp(z*j)
            vals.append(bump(j/(N//2))*(mixed(t/u)/(u*mixed(t))-1))
        hat=[sum(x*ce(-2j*pi*n*(j-N//2)/N) for j,x in enumerate(vals))/N
             for n in range(N)]
        maxcost=max(maxcost,sum(map(abs,hat))/eps)
        for a,b,c,d in product(range(0,r0+1,2),repeat=4):
            factors=[ce(2j*pi*j/N) for j in [a,b,c,d]]
            back=sum(x*prod(factors)**n for n,x in enumerate(hat))
            worst=max(worst,abs(back-vals[N//2+a+b+c+d]))
            sums+=1
    assert worst<1e-9 and maxcost<500
    print('common-mode identities, max error, max norm over width',sums,worst,maxcost)


def finite():
    directions()
    separation()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(521,'PrimitiveProjectiveRadialBounds')
