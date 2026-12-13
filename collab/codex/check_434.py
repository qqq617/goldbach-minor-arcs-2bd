"""Check the unit projections, their lifts, CRT and non-coprime periods in 434."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import gcd


@lru_cache(None)
def divs(k):
    return tuple(d for d in range(1,k+1) if k%d==0)


@lru_cache(None)
def units(k):
    return tuple(i for i in range(k) if gcd(i,k)==1)


def phi(k):
    return len(units(k))


@lru_cache(None)
def mob(k):
    return 1 if k==1 else -sum(mob(d) for d in divs(k) if d<k)


@lru_cache(None)
def star(q,n):
    return sum(mob(q//d)*phi(d) for d in divs(q) if n%d==0)


@lru_cache(None)
def project(k,Z,U):
    U=tuple(u for u in U if gcd(u,k)==1)
    small=[q for q in divs(k) if q<=Z]
    r={i:Q(sum(star(q,(i-u)%q) for q in small for u in U),phi(k)) for i in units(k)}
    sq=sum((sum(u%k==i for u in U)-r[i])**2 for i in r)
    high=Q(sum(star(q,(u-v)%q) for u in U for v in U for q in divs(k) if q>Z),phi(k))
    assert sq==high>=0 and sum(r.values())==len(U)
    return r


def finite():
    lifts=ramified=genuine=periods=singular=common=phases=0
    U=tuple(i*j for i in (11,13,17,19) for j in (23,29,31))
    for a in (2,3,5,7):
        for l in range(2,23):
            k=a*l
            for Z in (1,3,5,13,19):
                G=project(k,Z,U)
                for b,u in project(l,Z,U).items():
                    assert sum(t for i,t in G.items() if i%l==b)==u
                    lifts+=1
                    ramified+=int(l%a==0)
                for m in (1,2,7,13):
                    if gcd(m,l)!=1:
                        continue
                    A=1+l*17
                    b=A*pow(m,-1,l)%l
                    I=[i for i in units(k) if (a*m*i-a*A)%k==0]
                    assert I==[i for i in units(k) if i%l==b]
                    for p in (3,5,7):
                        left=sum((a*A-a*m*u)%(k*p)==0 and u%k in I for u in U)-sum(G[i] for i in I)/p
                        right=sum((A-m*u)%(l*p)==0 for u in U)-project(l,Z,U)[b]/p
                        assert left==right
                        genuine+=1
    for k in range(2,25):
        for A,a in ((33,2),(50,3),(101,7)):
            for u,v in permutations((2,3,5,7),2):
                if gcd(a*A,u*v)!=1:
                    continue
                t=k*u*v
                for i,b in project(k,5,U).items():
                    vals=[x for x in U if x%k==i]
                    m0=(a*A*pow(i,-1,k))%k
                    total=Q(0)
                    for m in range(m0,t,k):
                        f=sum((m*x-a*A)%(k*u)==0 for x in vals)
                        g=sum((m*y-a*A)%(k*v)==0 for y in vals)
                        total+=(f-b/u)*(g-b/v)
                    assert total==(len(vals)-b)**2
                    periods+=1
                    singular+=int(gcd(k,a*A)>1)
                    common+=int(gcd(k,u*v)>1)
                    for x in vals:
                        for y in vals:
                            if y>=x or gcd(x*v,y*u)!=1:
                                continue
                            g=(x-y)//k
                            z=pow(y*u,-1,x*v)
                            assert (1+k*g*u*z)%x==0
                            m=a*A*(1+k*g*u*z)//x
                            assert (m*x-a*A)%(k*u)==(m*y-a*A)%(k*v)==0
                            for h in (-5,1,8):
                                assert Q(m*h,t)==Q(a*A*h,x*t)+Q(A*g*a*h*z,x*v)
                                phases+=1
    print('lifts',lifts,'a|l',ramified,'true and projected',genuine)
    print('periods',periods,'singular',singular,'p|k',common,'phases',phases)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(434,'SimultaneousDilation')
