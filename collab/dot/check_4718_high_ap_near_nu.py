#!/usr/bin/env python3
"""Finite checks for the high-AP Gauss chart (RH/large sieve are analytic inputs)."""
from cmath import exp
from functools import lru_cache
from itertools import product
from math import gcd, pi


def e(x):
    return exp(2j*pi*(x % 1.0))


@lru_cache(None)
def units(q):
    return tuple(x for x in range(q) if gcd(x,q)==1)


@lru_cache(None)
def factors(q):
    out=[]
    z=q
    for p in range(2,q+1):
        if z%p:continue
        k=0; pk=1
        while z%p==0:
            z//=p;k+=1;pk*=p
        out.append((p,k,pk))
        if z==1:break
    return tuple(out)


@lru_cache(None)
def local_chars(p,k,primitive):
    q=p**k; U=units(q)
    if p==2 and k>=3:
        mid=2**(k-2)
        ix={(pow(5,j,q)*(-1)**a)%q:(a,j) for a in range(2) for j in range(mid)}
        tables=[{x:e(a*ix[x][0]/2+j*ix[x][1]/mid) for x in U}
                for a in range(2) for j in range(mid)]
    else:
        o=len(U)
        g=next((x for x in U if len({pow(x,i,q) for i in range(o)})==o),1)
        ix={pow(g,i,q):i for i in range(o)}
        tables=[{x:e(j*ix[x]/o) for x in U} for j in range(o)]
    if primitive:
        ker=[x for x in U if (x-1)%(q//p)==0]
        tables=[T for T in tables if any(abs(T[x]-1)>1e-8 for x in ker)]
    return tuple(tables)


@lru_cache(None)
def chars(q,primitive=True):
    fs=factors(q)
    def combine(parts):
        out={}
        for z in units(q):
            val=1+0j
            for tab,(_,_,pk) in zip(parts,fs): val*=tab[z%pk]
            out[z]=val
        return out
    return tuple(combine(parts) for parts in product(*(local_chars(p,k,primitive) for p,k,pk in fs)))


def conj_table(T):
    return {a:x.conjugate() for a,x in T.items()}


def tau(T,q):
    return sum(v*e(x/q) for x,v in T.items())


def P_q(q,x):
    if gcd(q,x)>1:return 0j
    value=1+0j
    for p,k,pk in factors(q):
        v=e((x*pow(q//pk,-1,pk)%pk)/pk)
        if k==1:v+=1/(p-1)
        value*=v
    return value


def K_c(c,z):
    assert gcd(z,c)==1
    out=1+0j
    for p,k,pk in factors(c):
        assert k==1
        v=pow(c//p,-1,p)
        out*=sum(e(((x+z*v*v*pow(x,-1,p))%p)/p) for x in units(p))-1/(p-1)
    return out


def projector_checks():
    xy=nonunit=mass=0
    for q in [1,2,3,4,5,6,7,8,9,10,12,16,18,20,25,27,45,72,81]:
        U=units(q)
        ts=[(T,tau(conj_table(T),q)) for T in chars(q)]
        seq=[P_q(q,x) for x in range(q)]
        for x in range(q):
            v=sum(g*T.get(x,0) for T,g in ts)/len(U)
            assert abs(seq[x]-v)<1e-11,(q,x,seq[x],v)
            xy+=1
        coeff=[sum(v*e(-k*x/q) for x,v in enumerate(seq))/q for k in range(q)]
        for k,v in enumerate(coeff):
            if gcd(k,q)>1:
                assert abs(v)<1e-11,(q,k,v)
                nonunit+=1
        assert sum(abs(v)**2 for v in coeff)<=1+1e-11
        assert abs(sum(abs(v)**2 for v in coeff)-sum(abs(v)**2 for v in seq)/q)<1e-11
        mass+=1
    return xy,nonunit,mass


def full_chart():
    c,u,r,A,eta,Q=35,5,7,2,3,11
    true_d=[103,107,109,113,127,131]
    weights={d:(1+(d%3))/7 for d in true_d}
    Tcs=chars(c)
    tested_chart=tested_crt=terminal=0
    for q,b in product([4,8,9,11,12,13],[1,2,3]):
        assert gcd(c,q*b)==1 and max(q*b,1)<min(true_d)
        g=q*b; cq=c*q
        Tqs=chars(q)
        modes={nu:sum(w*e(d*nu/cq) for d,w in weights.items()) for nu in units(cq)}
        crt_ap={d:sum(T[u%q].conjugate()*T[d%q] for T in Tqs) for d in true_d}
        for chi in Tcs:
            gc=tau(conj_table(chi),c)
            gt=tau(chi,c)
            lhs=gc*chi[A*g%c]/len(units(g))*sum(
                 w*chi[d%c].conjugate()*crt_ap[d] for d,w in weights.items())
            rhs=len(units(q))/(q*len(units(g)))*gc/gt*chi[A*b%c]*sum(
                 modes[nu]*chi[nu%c]*P_q(q,-nu*pow(r,-1,q)) for nu in modes)
            assert abs(lhs-rhs)<1e-10,(q,b,lhs,rhs)
            tested_chart+=1
            for xi in Tqs[:2]:
                conj_lam={z:chi[z%c]*xi[z%q].conjugate() for z in units(cq)}
                gt_both=tau(conj_lam,cq)
                expect=chi[q%c]*xi[c%q].conjugate()*gt*tau(conj_table(xi),q)
                assert abs(gt_both-expect)<1e-10,(q,b,gt_both,expect)
                tested_crt+=1
        for nu in list(modes)[:11]:
            z=(-A*b*nu*eta*pow(Q,-1,c))%c
            lhs=sum(tau(conj_table(T),c)/tau(T,c)*T[(-z)%c] for T in Tcs)/len(units(c))
            rhs=K_c(c,z)/c
            assert abs(lhs-rhs)<1e-10,(q,b,nu,lhs,rhs)
            terminal+=1
    return tested_chart,tested_crt,terminal


def corners():
    vals=[]
    for y,p,e,d,j in product([266975,267177],[498325,498527],[61649,61851],
                               [211499,215501],[0,1965]):
        q=p+e; l=d+j; s=q-l; f=y-l; h=y+s+q-1000000
        vals.append((2*h-s,s-f-10000,y-f+10000,1000000+f+h-2*(y+s),3*s+h-2*(y+s)))
    assert max(x[0] for x in vals)==3989
    assert min(x[1] for x in vals)>270000 and min(x[2] for x in vals)>210000
    assert max(x[4] for x in vals)==-8839 and max(abs(x[3]) for x in vals)==0
    assert 3989-10000==-6011
    return len(vals)


if __name__=='__main__':
    print(f"{projector_checks()} local values/zero frequencies/masses "
          f"/ {full_chart()} two-Gauss, CRT, Kloosterman identities / {corners()} scale corners")

