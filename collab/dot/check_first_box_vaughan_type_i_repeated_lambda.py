#!/usr/bin/env python3
"""Finite checks for the smooth-long Type I repeated-local-residue criterion."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd


def e(n,d):
    return exp(2j*pi*(n % d)/d)


crt = residue = inject = 0
profiles = (
    (101,71,5,2,3,3,15), (101,89,3,2,2,2,6), (103,67,3,3,4,2,21),
    (107,83,2,2,6,3,13), (109,79,5,1,6,6,9),
)
A=1009
for u,d,ell,delta,g,rho,R in profiles:
    assert u-d==ell*delta*g and gcd(g,rho*R)==rho and gcd(u,R)==1
    assert gcd(d,u*R)==1
    g1=g//rho
    xu=(-A*pow(ell*delta*rho,-1,u))%u
    x=(A*g1*pow(d,-1,u*R))%(u*R)
    assert x%u==xu
    seen=set()
    for G in range(1,R):
        dd=u-ell*delta*rho*G
        if dd!=0 and gcd(dd,R)==1:
            z=G*pow(dd,-1,R)%R
            assert z not in seen
            seen.add(z)
            inject+=1
    for s,h in product(range(19,44),(-7,-2,-1,1,6)):
        if gcd(s,u*R)!=1:
            continue
        lam=h*pow(s,-1,R)%R
        k=(h-lam*s)//R
        assert R*k==h-lam*s
        direct=e(x*h*pow(s,-1,u*R),u*R)
        decom=e((x%R)*pow(u,-1,R)*lam,R)*e(xu*(lam*pow(R,-1,u)+k*pow(s,-1,u)),u)
        assert abs(direct-decom)<1e-8
        crt+=1
    for lam,mu in product(range(R),repeat=2):
        lp=(lam-mu)%R
        wrap=(lam-lp-mu)//R
        assert wrap in (0,-1) and lam-lp==mu+R*wrap
        assert abs(e(xu*(lam-lp)*pow(R,-1,u),u)
                   -e(xu*mu*pow(R,-1,u),u)*e(xu*wrap,u))<1e-8
        residue+=1


primitive=0
for s,t,h,hp,R in product(range(20,38),range(20,38),
                             (-7,-4,-1,1,4,7),(-7,-4,-1,1,4,7),(4,7,9,11,15)):
    if gcd(s*t,R)!=1:
        continue
    a1,a2=gcd(h,s),gcd(hp,t)
    ss,tt=s//a1,t//a2
    a,b=h//a1,hp//a2
    v=gcd(ss,tt)
    S,T=ss//v,tt//v
    Delta=a*T-b*S
    assert ((h*t-hp*s)%R==0)==(Delta%R==0)
    if Delta==0 or Delta%R:
        continue
    d=gcd(v,Delta//R)
    Q,k=v//d*S*T,Delta//(R*d)
    assert gcd(Q,k)==1
    assert F(k,Q)==(F(h,s)-F(hp,t))/R
    assert v<=F(2*7*37,a1*a2*R)
    assert F(abs(k),Q)<=F(2*7,20*R)
    for u in (17,19,23,31,41):
        assert (gcd(s*t,u)==1)==(gcd(a1*a2*d*Q,u)==1)
    primitive+=1


repeat=0
for R in range(3,25):
    vals=[complex((13*i+3)%7,(5*i-2)%11) for i in range(R)]
    F0=sum(abs(z)**2 for z in vals)
    mass=0
    for lam,lp,mu in product(range(R),range(R),range(1,R)):
        l2=(lam-mu)%R
        l4=(lp-mu)%R
        if len({lam,l2,lp,l4})<4:
            mass+=abs(vals[lam]*vals[l2]*vals[lp]*vals[l4])
            repeat+=1
    assert mass<=3*F0*F0+1e-7


rows=[]
for n,p,q in product(*[tuple(map(F,i)) for i in
                         ((".28995",".29005"),(".262265",".26306"),(".5624",".5625"))]):
    f=n-p
    h=2*q+f-1
    s=q-p
    rows.append((2*f-s,3*f+2*h-2*s,s+h-n-p+2*f,3*h-n-p+3*f,
                 h-(s+f)/2,h-s,h-n,2*h-s,h+f-n))
maxima=tuple(max(r[i] for r in rows) for i in range(len(rows[0])))
assert maxima==tuple(map(F,("-.244565","-.211545","-.043725","-.010605",
                            "-.011225","-.14745","-.137265",".005335","-.10948")))
print("composite-CRT / wrap / injectivity:",crt,residue,inject)
print("primitive divisor and unit cases:",primitive)
print("repeated-label cases (including 2µ=0):",repeat)
print("endpoint corners:",len(rows))
print("relative maxima:"," ".join(f"{float(x):.6f}" for x in maxima))
