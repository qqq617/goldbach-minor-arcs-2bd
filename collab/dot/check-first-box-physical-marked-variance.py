from fractions import Fraction as F
from math import gcd
from itertools import product

def phi(n):
    return sum(gcd(a,n)==1 for a in range(n))

def one(A,u,m,v,p):
    return F(int((A-m*u)%(v*p)==0)) - F(int(gcd(m*u,v*p)==1),phi(v*p))

mean_cases=complete_cases=proj_cases=0
for D,b,J in [(5,7,1),(5,7,8),(7,11,9),(5,11,4)]:
    ell=D*b*J
    primes=[19,23,29,31,37,41,43]
    ps=[47,53]
    A=13
    # Toy data need only the original unit gates; primes need not exceed ell.
    assert all(gcd(u,A*ell)==1 for u in primes)
    alpha=[F(-2),F(1,2),F(1),F(3),F(-1,3),F(2),F(-4)]
    beta=[F(2),F(-1)]
    ts=[t for t in range(ell) if gcd(t,ell)==1]
    for m in range(1,ell+60):
        if gcd(m,ell)!=1:
            continue
        t=A*pow(m,-1,ell)%ell
        def G(x):
            return sum(c*(sum(a for u,a in zip(primes,alpha)
                       if u%ell==x and (A-m*u)%p==0)
                    - F(int(m%p!=0),phi(ell)*phi(p))*sum(alpha))
                    for p,c in zip(ps,beta))
        gt=G(t)
        assert gt==sum(a*c*one(A,u,m,ell,p)
                       for u,a in zip(primes,alpha) for p,c in zip(ps,beta))
        # Reuse exact per-fiber averages of the same AP count.
        observed=[]
        for mark in [D,b,D*b]:
            v=ell//mark
            compatible=[x for x in ts if x%v==t%v]
            assert len(compatible)==phi(mark)
            mean=sum(map(G,compatible))/phi(mark)
            expected=sum(a*c*one(A,u,m,v,p)
                     for u,a in zip(primes,alpha) for p,c in zip(ps,beta))/phi(mark)
            assert mean==expected
            observed.append(mean)
            mean_cases+=1
        centered=gt-observed[0]-observed[1]+observed[2]
        kernel=sum(a*c*int(u%J==t%J)*int((A-m*u)%p==0)
                   *(int(u%D==t%D)-F(1,D-1))*(int(u%b==t%b)-F(1,b-1))
                   for u,a in zip(primes,alpha) for p,c in zip(ps,beta))
        assert centered==kernel
        proj_cases+=1

# All four complete-period densities, including genuinely same p.
for v,p,r,u,d in product([1,2,3,4,5,7,9,10,12], [17,19], [17,19],
                              [5,7,11,13], [5,7,11,13]):
    A=1
    if gcd(u*d,v*p*r)!=1:
        continue
    L=v*p*r if p!=r else v*p
    if p!=r:
        exp=F(int((u-d)%v==0),L)-F(1,phi(v)*L)
    else:
        exp=F(int((u-d)%L==0),L)-F(1,phi(L)*L)
    got=sum(one(A,u,m,v,p)*one(A,d,m,v,r) for m in range(L))/L
    assert got==exp
    complete_cases+=1

z0,z1,s0,s1,p0,p1,e0,e1,a0,a1,d0,d1=map(
    F,[".28995",".29005",".29989",".300185",".49995",".5",
       ".06245",".0625","0",".00262",".199815",".20006"])
assert e1+2*s1+z1-1==F("-.04708")
assert a1+2*s1+z1-1==F("-.10696")
assert e1-z0==F("-.22745")
assert a1-z0==F("-.28733")
assert d1+a1-z0==F("-.08727")
assert (z1+2*s1+2*p1+2*a1-2)/4==F("-.026085")
print(f"{mean_cases} true sampled mean identities, {proj_cases} exact marked expansions, "
      f"{complete_cases} complete covariance periods and six exact exponent checks passed")
