from itertools import product
from fractions import Fraction as F
from math import gcd
from collections import defaultdict
import cmath

def unit(n,c): return gcd(n,c)==1

def lift_cases():
    n=0
    for u,r,p,q in [(5,7,11,13),(7,11,17,19),(13,17,19,23)]:
        c=u*r
        for X in range(1,c):
            if not unit(X,c): continue
            for i,j in product(range(-40,41),repeat=2):
                if (p*i-X)%c or (q*j-X)%c:
                    continue
                if p*i==q*j:
                    assert i%q==0 and j%p==0
                    assert i//q==j//p and (p*q*(i//q)-X)%c==0
                    assert unit(i//q,c)
                n+=1
        for m in range(-30,31):
            if not unit(m,c): continue
            X=p*q*m%c
            assert (p*q*m-X)%c==0 and unit(X,c)
            assert p*(q*m) == q*(p*m)
    return n

def characters(p):
    g=next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
    log={pow(g,j,p):j for j in range(p-1)}
    return [[0j]+[cmath.exp(2j*cmath.pi*i*log[x]/(p-1)) for x in range(1,p)]
            for i in range(p-1)]

def multiplicative_bins():
    n=0
    for u,r in [(5,7),(7,11)]:
        c=u*r
        C_u=characters(u); C_r=characters(r)
        Ds=[D for D in [13*17,13*19,17*19,17*23,19*23,19*29,23*29] if unit(D,c)]
        W=[complex(j-2,(j*j)%5-2) for j in range(len(Ds))]
        buckets=defaultdict(complex)
        for D,w in zip(Ds,W): buckets[D%c]+=w
        energy=sum(abs(v)**2 for v in buckets.values())
        acc=0.0
        for i,j in product(range(u-1),range(r-1)):
            chi=lambda a: C_u[i][a%u]*C_r[j][a%r]
            acc+=abs(sum(w*chi(D).conjugate() for D,w in zip(Ds,W)))**2
            if i and j:
                tau=sum(chi(x).conjugate()*cmath.exp(2j*cmath.pi*x/c)
                            for x in range(c))
                assert abs(abs(tau)**2-c)<1e-8
                for D,k in product(Ds[:3],range(c)):
                    lhs=sum(chi(x).conjugate()*
                                cmath.exp(2j*cmath.pi*(k*x*pow(D,-1,c)%c)/c)
                            for x in range(c))
                    rhs=tau*chi(k)*chi(D).conjugate()
                    assert abs(lhs-rhs)<1e-8
                    n+=1
        assert abs(acc/((u-1)*(r-1))-energy)<1e-8
    return n

def endpoints():
    e=max(2*(z+s+q-1)-z
        for z,s,q in product((F('.28995'),F('.29005')),
                           (F('.29989'),F('.300185')),(F('.5624'),F('.5625'))))
    assert e==F('.01542')<F('.016')
    return float(e)

if __name__=='__main__':
    print(lift_cases(),'same-lift and modular charts')
    print(multiplicative_bins(),'primitive Gauss identities in exact multiplicative bins')
    print('exact h²/N power',endpoints())

