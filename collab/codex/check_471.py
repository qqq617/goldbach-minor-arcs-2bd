"""The two restricted projections at a common modulus, including shared primes."""
from collections import defaultdict
from itertools import product
from math import gcd,lcm
from fractions import Fraction as Q

from check_440 import residual,units


def finite():
    U=tuple(i*j for i in (5,7,11,13) for j in (7,11,17))
    tests=shared=differs=nonsquare=rows=cross=phases=0
    choices=(1,2,4,5,7,10,11,14,15,21,25,35)
    for k,x,y in product(range(2,12),choices,choices):
        d=gcd(x,y)
        j=k*d
        L=k*lcm(x,y)
        Z=3
        B0=residual(j,Z,U)
        vectors=[]
        large=[]
        for z in (x,y):
            good=tuple(i for i in U if gcd(i,z//d)==1)
            bad=tuple(i for i in U if gcd(i,z//d)>1)
            B=residual(j,Z,good)
            C=residual(j,Z,bad)
            lifted=defaultdict(int)
            big=residual(k*z,Z,U)
            for i,v in big.items():
                lifted[i%j]+=v
            assert B==lifted
            assert all(B[i]+C[i]==B0[i] for i in B)
            energy=sum(t*t for t in C.values())
            raw=[sum(u%j==i for u in bad) for i in units(j)]
            assert energy<=sum(n*n for n in raw)<=len(bad)*max(raw)
            vectors.append(B)
            large.append(big)
            shared+=bool(bad)
        B1,B2=vectors
        a,b=large
        left=sum(a[z%(k*x)]*b[z%(k*y)] for z in units(L))
        right=sum(B1[i]*B2[i] for i in B0)
        assert left==right
        differs+=int(right!=sum(r*r for r in B0.values()))
        nonsquare+=int(B1!=B2)
        e0=sum(t*t for t in B0.values())
        e1=sum((t-B1[i])**2 for i,t in B0.items())
        e2=sum((t-B2[i])**2 for i,t in B0.items())
        assert abs(left)<=2*e0+e1+e2
        tests+=1
        rows+=len(units(L))
    for c,d,u,v in product(U,U,choices,choices):
        assert (gcd(c*v,d*u)==1)==(gcd(c,d)==gcd(u,v)==gcd(c,u)==gcd(d,v)==1)
        cross+=int(gcd(c*v,d*u)==1 and gcd(c*d,u*v)>1)
    for r,t,p,p1,q in product(U,(5,7,11),range(2,9),(1,2,3,4),(1,2,3)):
        K=p*p1
        M=r*t
        if gcd(t,r)==1 or gcd(K*q,M)!=1:continue
        for i,j in product(range(q),(-4,-1,0,1,5)):
            z=q*j-K*i
            a=Q(j*pow(M,-1,K),K)
            b=Q(z,q*M*K)+Q(i,q*M)-Q(z*pow(q*K,-1,M)+i*pow(q,-1,M),M)
            assert (a-b).denominator==1
            phases+=1
    assert min(tests,shared,differs,nonsquare,rows,cross,phases)>0
    print('periods',tests,'unit rows',rows,'restricted lists',shared)
    print('different vectors',nonsquare,'old formula fails',differs)
    print('allowed cross coincidences',cross,'mixed phases',phases)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(471,'RestrictedProjection')
