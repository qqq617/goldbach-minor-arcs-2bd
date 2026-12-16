"""Finite CRT phases, asymmetric projection, and exact corner checks."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

def crt(*pairs):
    n=1
    for _,q in pairs: n*=q
    return sum(a*(n//q)*pow(n//q,-1,q) for a,q in pairs)%n

def e(a,q):
    return exp(2j*pi*(a%q)/q)

n=0
for u,v,p in ((11,17,5),(13,23,7),(17,29,11)):
    c=u*v*p
    for x,yv,yp in product(range(1,u),range(v),range(p)):
        z=crt((x,u),(yv,v),(yp,p))
        if yp==0:
            assert z%p==0
            assert z//p==crt((x*pow(p,-1,u),u),(yv*pow(p,-1,v),v))
        if yv==0:
            assert z%v==0
            assert z//v==crt((x*pow(v,-1,u),u),(yp*pow(v,-1,p),p))
        if yp==yv==0:
            assert z//(v*p)==(x*pow(v*p,-1,u))%u
        n+=1
print("zero-stripe CRT exact whole coordinate checks",n)

rng=Random(4781)
n=short=long=both=0
for u,v,p in ((11,17,5),(13,23,7),(17,29,11)):
    c=u*v*p
    s,t=31*3,37*19
    Q=s*t
    assert gcd(c,Q)==gcd(s,t)==1
    for a,b in product(range(-9,10),range(-23,24)):
        if abs(a)*abs(b)==0 or gcd(a,s)!=1 or gcd(b,t)!=1: continue
        k=a*t-b*s
        assert k and gcd(k,Q)==1
        x=rng.randrange(1,u); yv=rng.randrange(v); yp=rng.randrange(p)
        z=crt((x,u),(yv,v),(yp,p))
        f=e(k*z*pow(Q,-1,c),c)
        X0=crt((x,u),(yv,v)); X1=crt((x,u),(yp,p))
        a0=sum(e(k*crt((x,u),(yv,v),(u0,p))*pow(Q,-1,c),c)
                    for u0 in range(p))/p
        a1=sum(e(k*crt((x,u),(v0,v),(yp,p))*pow(Q,-1,c),c)
                    for v0 in range(v))/v
        a2=(e((k//(p*v))*x*pow(Q,-1,u),u) if k%(p*v)==0 else 0)
        assert abs(a0-(e((k//p)*X0*pow(Q,-1,u*v),u*v) if k%p==0 else 0))<1e-10
        assert abs(a1-(e((k//v)*X1*pow(Q,-1,u*p),u*p) if k%v==0 else 0))<1e-10
        g=f-a0-a1+a2
        assert abs(g-(f if k%p and k%v else 0))<1e-10
        n+=1; short+=k%p==0; long+=k%v==0; both+=k%(p*v)==0
assert both>0
print("primitive label, principal CRT, double projector checks",n,short,long,both)

# Include a function of both right coordinates with exact rational energy.
n=0
for v,p in ((5,3),(7,5),(11,7)):
    B={(yv,yp):F(rng.randrange(-8,9),9) for yv,yp in product(range(v),range(p))}
    P={yv:sum(B[yv,yp] for yp in range(p))/p for yv in range(v)}
    V={yp:sum(B[yv,yp] for yv in range(v))/v for yp in range(p)}
    PP=sum(P.values())/v
    assert PP==sum(V.values())/p
    C={(yv,yp):B[yv,yp]-P[yv]-V[yp]+PP for yv,yp in B}
    assert all(sum(C[yv,yp] for yp in range(p))==0 for yv in range(v))
    assert all(sum(C[yv,yp] for yv in range(v))==0 for yp in range(p))
    assert v*p*PP**2<=p*sum(b*b for b in P.values())<=sum(b*b for b in B.values())
    assert p*P[0]**2 <= sum(B[0,yp]**2 for yp in range(p))
    assert all(B[yv,yp]==C[yv,yp]+P[yv]+V[yp]-PP for yv,yp in B if yv and yp)
    n+=1
print("exact orthogonality/stripe contraction tests",n)

bounds=[(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
        (".211499",".215501"),("0",".001965")]
rows=[]
for y,pi,eta,d,j in product(*[map(F,b) for b in bounds]):
    q=pi+eta; sig=q-d-j; h=y+sig+q-1; rho=eta-j
    v=sig-rho; m=2*h-sig
    rows.append((2*m-rho,2*m-v,2*m+sig+h-2*y,2*m+rho-h,
        m-rho,m+rho-h,m-h,sig+h-2*y,sig+h-2*(y+rho),
        v+h-2*y,rho+h-y))
peaks=list(map(max,zip(*rows)))
assert peaks==list(map(F,("-.053873","-.279050","-.001063","-.106605",
                       "-.057862","-.110594","-.172445","-.008839",
                       "-.132541","-.070690","-.028892")))
print("exact corners",[str(p) for p in peaks],[float(p) for p in peaks])
