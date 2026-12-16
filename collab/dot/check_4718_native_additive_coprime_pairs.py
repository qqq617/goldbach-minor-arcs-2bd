"""Finite support product lifts, full Markov marginals, and arithmetic budgets."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(4718758)
tests=0
for u,A,L in ((11,37,4),(17,29,6),(19,53,8),(29,97,13)):
    P=[p for p in (3,5,7,11,13) if p!=u]
    intervals=[range(1,L+1),range(-L,0),range(-L,L+1)]
    for ll in intervals:
        pairs=[(l,p) for l,p in product(ll,P) if gcd(l,u)==1]
        for x in range(1,u):
            products={l*p for l,p in pairs if l*p%u==(-A*pow(x,-1,u))%u}
            fake=sum(1 for l,p in pairs if -A*pow(l*p,-1,u)%u==x)
            expected=sum(1 for z in products for p in P if z%p==0 and z//p in ll)
            assert fake==expected
            if pairs:
                products_all={l*p for l,p in pairs}
                assert len(products)<=1+(max(products_all)-min(products_all))//u
            assert all(((-A*pow(l,-1,u))*pow(p,-1,u))%u==(-A*pow(l*p,-1,u))%u
                       for l,p in pairs)
            tests+=1
print("original inverse sample l·p product-lift identities",tests)

tests=0
for v,p in ((5,3),(7,5),(11,7)):
    yy=list(product(range(v),range(p)))
    A={a:F(rng.randrange(-9,10),9) for a in yy}
    B={a:F(rng.randrange(-9,10),9) for a in yy}
    Av={b:sum(A[a,b] for a in range(v))/v for b in range(p)}
    Ap={a:sum(A[a,b] for b in range(p))/p for a in range(v)}
    meanA=sum(A.values())/(v*p)
    PA={y:A[y]-Av[y[1]]-Ap[y[0]]+meanA for y in yy}
    Bv={b:sum(B[a,b] for a in range(v))/v for b in range(p)}
    Bp={a:sum(B[a,b] for b in range(p))/p for a in range(v)}
    meanB=sum(B.values())/(v*p)
    PB={y:B[y]-Bv[y[1]]-Bp[y[0]]+meanB for y in yy}
    assert sum(PA[y]*PB[y] for y in yy)==sum(A[y]*PB[y] for y in yy)
    assert v*Av[0]**2<=sum(A[a,0]**2 for a in range(v))
    assert p*Ap[0]**2<=sum(A[0,b]**2 for b in range(p))
    basis=[]
    for m in range(4):
        def w(a,b):
            ans=F(1)
            for i,size in enumerate((v,p)):
                if m>>i&1: ans/=size
                elif a[i]!=b[i]: return F(0)
            return ans
        assert all(sum(w(a,b) for b in yy)==1 for a in yy)
        assert all(sum(w(a,b) for a in yy)==1 for b in yy)
        basis.append(sum(w(a,b)*A[a]*B[b] for a,b in product(yy,repeat=2)))
        tests+=1
    assert sum(A[y]*PB[y] for y in yy)==sum((-1)**m.bit_count()*basis[m] for m in range(4))
print("all-right coupling original-label marginals and zero stripe contractions",tests)

tests=0
for v,p in ((5,3),(7,5),(11,7)):
    r=v*p
    for a,b in product(range(r),repeat=2):
        chi1=[exp(2j*pi*(a*y%r)/r) if gcd(a,r)==1 else 0 for y in range(r)]
        chi2=[exp(2j*pi*(b*y%r)/r) if gcd(b,r)==1 else 0 for y in range(r)]
        lhs=sum(x*y.conjugate() for x,y in zip(chi1,chi2))
        assert abs(lhs-(r if gcd(a*b,r)==1 and a==b else 0))<1e-10
        tests+=1
print("full-additive pair kernel incl both local axes",tests)

bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
rows=[]
for y,pi,eta,d,j in product(*[map(F,b) for b in bounds]):
    q=pi+eta; sig=q-d-j; h=y+sig+q-1; rho=eta-j
    f=y-d-j; m=2*h-sig
    rows.append((f-rho,f+rho-h,f-h,f-3*rho,2*m-f,2*m+sig+h-2*y))
vals=list(map(max,zip(*rows)))
assert vals==list(map(F,("-.005971","-.058299","-.119948","-.125339","-.047700","-.001063")))
print("sample/product and weighted projection exact corners",vals,list(map(float,vals)))
