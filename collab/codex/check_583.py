"""Varying short-dilation tables, common sample and exact collisions."""
from itertools import product,permutations
from math import gcd,pi
from cmath import exp
from collections import defaultdict
from fractions import Fraction as Q
from check_574 import samples


def finite():
    err=0.
    S=[37,41,43,47]
    H=[-2,-1,1,2]
    scales=[(m,n) for m,n in product(range(1,4),range(1,4)) if gcd(m,n)==1]
    total=0
    sample=0
    for u,r in ((11,37),(13,41),(19,47)):
        c=u*r
        pts=[g*pow(u-l*g,-1,c)%c for l,g,_,_ in samples(u,r,4,2)]
        sample+=len(pts)
        add=[exp(2j*pi*x/c) for x in range(c)]
        vals=defaultdict(complex)
        table=defaultdict(complex)
        diag=defaultdict(complex)
        target=0
        for m,n in scales:
            beta={(s,j):((m*s+j*n)%11+1j*((s-m*j*n)%7))/14
                  for s,j in product(S,H) if c%s}
            f=(m+3*n*1j)/20
            for x in pts:
                t=sum(w*add[6*x*m*j*pow(s*n,-1,c)%c] for (s,j),w in beta.items())
                vals[m,n]+=abs(t)**2
            for (s,a),(t,b) in product(beta,repeat=2):
                coef=beta[s,a]*beta[t,b].conjugate()*f
                z=Q((a*t-b*s)*m,s*t*n)
                if s==t:
                    diag[m,n,z]+=coef
                else:
                    table[z]+=coef
                total+=1
            target+=f*vals[m,n]
        def acc(z):
            return sum(add[6*x*z.numerator*pow(z.denominator,-1,c)%c] for x in pts)
        off=sum(val*acc(z) for z,val in table.items())
        same=sum(val*acc(z) for (m,n,z),val in diag.items())
        err=max(err,abs(target-off-same))
        for e in range(1,8):
            for s,t in permutations(S,2):
                for a,b in product(H,repeat=2):
                    assert Q(e*a*t-e*b*s,e*s*t)==Q(a*t-b*s,s*t)
                    assert gcd(e*a,e*b,e)==e
    assert err<1e-8
    print('sample positions, pairs, max reconstruction error',sample,total,err)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(583,'VariableWeightsOnShortDilations')
