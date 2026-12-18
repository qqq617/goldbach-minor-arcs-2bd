"""Finite checks for the conditional sampled-fourth bridge (no analytic bound)."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd

def e(a,n): return exp(2j*pi*(a%n)/n)
def units(n): return [x for x in range(n) if gcd(x,n)==1]
def inv(x,n): return pow(x,-1,n)
def divs(n): return [x for x in range(1,n+1) if n%x==0]
def fac(n):
    D={}
    p=2
    while p*p<=n:
        while n%p==0: D[p]=D.get(p,0)+1; n//=p
        p+=1
    if n>1: D[n]=1
    return D
def prod(xs):
    y=1
    for x in xs:y*=x
    return y
def crt(a,r,b,s): return (a*s*inv(s,r)+b*r*inv(r,s))%(r*s)
def chars(p):
    g=next(g for g in range(1,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    dlog={pow(g,k,p):k for k in range(p-1)}
    return [[e(k*dlog[x],p-1) if x else 0j for x in range(p)] for k in range(p-1)]

centers=gauss=maps=count=0
for d in (3,5,7,11,13):
    ch=chars(d)
    for f in (7,11,13,35,77):
        if gcd(d,f)!=1:continue
        for h in list(range(-d+1,0))+list(range(1,d)):
            for C in range(d):
                lhs=sum(sum(c[x].conjugate()*e(x,d) for x in units(d))
                        *c[(-C*inv(f*h,d))%d] for c in ch[1:])/(d-1)
                rhs=e(-C*inv(f*h,d),d)-sum(e(C*z*inv(f,d),d) for z in units(d))/(d-1)
                assert abs(lhs-rhs)<2e-9
                if C==0:assert abs(lhs)<2e-9
                centers+=1
        P=fac(f)
        assert all(v==1 for v in P.values())
        locals=[chars(p)[1] for p in P]
        chi=[prod(c[x%p] for p,c in zip(P,locals)) for x in range(f)]
        tau=sum(chi[x].conjugate()*e(x,f) for x in units(f))
        assert abs(abs(tau)**2-f)<2e-8
        for C in range(-f,f):
            lhs=tau*chi[(-C*inv(d,f))%f]
            rhs=sum(chi[x].conjugate()*e(-C*x*inv(d,f),f) for x in units(f))
            assert abs(lhs-rhs)<2e-8
            if gcd(C,f)>1:assert abs(rhs)<2e-8
            gauss+=1

for p,d,A in [(36,5,7),(60,7,11),(72,5,7),(84,5,11),(108,5,7),(150,7,11)]:
    for a in divs(p):
        a0=prod(s**v for s,v in fac(p).items() if a%(s**v)==0)
        a1=a//a0
        for m in divs(p//a):
            if gcd(m,(p//a)//m)!=1 or any(v!=1 for v in fac(m).values()):continue
            f=p//(a*m);q=d*f;j=d*p
            for t0,t1 in product(divs(a0),divs(m)):
                c1=a1*t1*q
                for h in [-2,-1,1,2]:
                    Yd=(-A*inv(a0*m*h,d))%d
                    groups={}
                    for Y0 in [y for y in units(q) if y%d==Yd]:
                        for k1 in range(a1*t1):
                            Y1=t1*Y0+q*k1
                            g0=gcd(Y1,c1)
                            assert gcd(g0,q)==1 and a1*t1%g0==0
                            Y2=Y1//g0
                            c2=c1//g0
                            for t in divs(t0):
                                c=c2*t
                                b=a0*m*g0//(t1*t)
                                assert j==b*c and (a*m)%b==0
                                for k0 in units(t):
                                    Y=crt((t*Y2)%c2,c2,(-c2*k0)%t,t)
                                    assert gcd(Y,c)==1 and (b*h*Y+A)%d==0
                                    assert Y not in groups.setdefault((g0,t),set())
                                    groups[(g0,t)].add(Y);count+=1
                    for (g0,t),Ys in groups.items():
                        c=c1//g0*t;b=j//c
                        assert Ys=={Y for Y in units(c) if (b*h*Y+A)%d==0}
                        maps+=1

corners=list(product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))))
assert max(z+s/2+q-1-F(".0027") for z,s,q in corners)==F("-.0000575")
assert max(z/2+3*q/2-1 for z,s,q in corners)==F("-.011225")
assert min(z+s-q for z,s,q in corners)==F(".02734")
assert (F(".0165")-F(".02734"))/2 <= -F(".0054")
print(centers,gauss,maps,count)
