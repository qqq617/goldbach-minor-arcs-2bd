"""Small two-factor strip and exact outer group algebra/exponents."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from cmath import exp,pi

checked=0
for v,p,u in product((11,13),(3,5,7),(17,19)):
    r=v*p
    e=lambda q,t: exp(2j*pi*(t%q)/q)
    table=[((m*m+3)%17)-8 for m in range(-22,31)]
    M=list(range(-22,31))
    for k in range(1,p):
        lhs=sum(abs(sum(w*e(r,m*(a*p+k*v)) for m,w in zip(M,table)))**2 for a in range(v))
        rhs=v*sum(abs(sum(w*e(p,k*m) for m,w in zip(M,table) if m%v==b))**2 for b in range(v))
        assert abs(lhs-rhs)<1.e-6
        checked+=1
    for a in range(-25,26):
        s=23*2
        assert gcd(s,u*r)==1
        freqa=(a*pow(u*s,-1,r))%r
        assert (r//gcd(r,freqa) in (1,v))==(a%p==0)
        if a%p==0:
            for x in (1,5,13):
                assert abs(e(u*r,a*pow(s,-1,u*r)*x)-e(u*v,(a//p)*pow(s,-1,u*v)*x))<1.e-10
print("compressed Parseval tests",checked)

rows=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in [
    (".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
    (".211499",".215501"),("0",".001965")]]):
    rho=eta-j; sig=pi+eta-d-j; h=y+sig+pi+eta-1; v=pi-d; f=y-d-j
    vol=sig+h+rho-2*y
    rows.append((2*rho-(2*sig-h-v),vol,max(-2*rho,vol-2*rho),
       2*h-sig-f,2*h-sig-f+max(-rho,vol-rho)))
z=[max(r[i] for r in rows) for i in range(5)]
print("short-LS, reduced volume, global principal, nonprincipal, principal",z,[float(a) for a in z])
assert z==list(map(F,("-.110594",".053012","-.070690","-.051689","-.060730")))

