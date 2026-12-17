#!/usr/bin/env python3
"""Finite affine-mean identities and exact scales for the pre-Selberg Type-I option."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from functools import lru_cache

@lru_cache(None)
def div(n):
    return tuple(a for a in range(1,n+1) if n%a==0)

@lru_cache(None)
def mu(n):
    return 1 if n==1 else -sum(mu(d) for d in div(n)[:-1])

def unit(n):
    return range(1,n) if all(n%d for d in range(2,int(n**.5)+1)) else [a for a in range(n) if gcd(a,n)==1]

affine = lifts = mean = 0
for u,R,q in product((5,7,11,13), range(2,28), range(2,24)):
    if gcd(u,R*q)>1:
        continue
    for e in div(R):
        if gcd(e,q)>1:
            continue
        for z in range(u):
            t0 = (-z*pow(u,-1,e))%e if e>1 else 0
            ze = (z+u*t0)//e
            assert z+u*t0 == e*ze and 0<=ze<u
            assert ze == pow(e,-1,u)*z%u
            # z+ut divisible by e iff t=t0 mod e, and exact affine rescaling.
            for t1 in (-2,0,3):
                t=e*t1+t0
                assert z+u*t == e*(ze+u*t1)
                assert t+F(z,u) == e*(t1+F(ze,u))
                assert (t+z*pow(u,-1,q)-e*(t1+ze*pow(u,-1,q)))%q==0
                lifts+=1
            beta=ze*pow(u,-1,q)%q
            for v in (-q-1,-u,0,u,2*u+1):
                lhs=(F(ze,u)-beta)*F(v,q)
                rhs=F(ze*v*pow(q,-1,u),u)
                assert (lhs-rhs).denominator==1
                affine+=1
        for v in range(-2*u,2*u+1):
            all_phases=[z*pow(e,-1,u)*v*pow(q,-1,u)%u for z in range(u)]
            assert (set(all_phases)=={0} if v%u==0 else sorted(all_phases)==list(range(u)))
            mean+=1

coprime=assign=0
for s1,s2,s3,s4 in product(range(1,10),repeat=4):
    common=gcd(s1*s2,s3*s4)
    assert sum(mu(b) for b in div(common)) == (common==1)
    coprime+=1
for s,t in product(range(1,20),repeat=2):
    for b in range(1,42):
        if mu(b)==0:
            continue
        assert sum(mu(gcd(d,e)) for d,e in product(div(b),repeat=2)
                   if lcm(d,e)==b and s%d==t%e==0)==(s*t%b==0)
        assign+=1

peaks=0
for c in (35,55,77,91,143):
    for S,H in ((10,4),(15,5),(21,7)):
        for x in range(1,c):  # includes artificial z=0 with a nonzero right unit
            all_records=[(s,n) for s in range(S,2*S) if gcd(s,c)==1
                         for n in range(-c//H,c//H+1) if (s*n-x)%c==0]
            for d in range(S//H+1,2*S):
                if gcd(d,c)>1:
                    continue
                rec=[(s//d,n) for s,n in all_records if s%d==0]
                xd=x*pow(d,-1,c)%c
                assert xd!=0
                for t,n in rec:
                    assert (t*n-xd)%c==0 and t*n!=0
                    assert abs(t*n)<=2*c
                assert len(rec)<=sum(2*len(div(abs(xd+k*c))) for k in range(-3,3))
                peaks+=len(rec)

corner=list(product((F('.5624'),F('.5625')),(F('.28995'),F('.29005')),
                    (F('.262265'),F('.26306')),(F(0),F('.02780'))))
uaxis=[]; unit1=[]; unit2=[]; gate=[]
for q,n,p,rho in corner:
    sig=q-p; f=n-p; h=2*q+n-p-1
    uaxis.append(h-(f+n)/2-5*rho/2)
    unit1.append(h-sig/2-f/2-2*rho)
    unit2.append(3*h/2-n-f/2-rho)
    gate.append((h+sig)/2-sig+rho)
assert max(uaxis)==F('-.0061325')
assert max(unit1)==F('-.011225')
assert max(unit2)==F('-.074765')
assert max(gate)<0
print("affine phases / lifts / additive means:",affine,lifts,mean)
print("coprimality / factor assignments / peak incidences:",coprime,assign,peaks)
print("normalized W powers:",str(max(uaxis)),str(max(unit1)),str(max(unit2)))
