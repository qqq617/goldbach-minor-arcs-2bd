#!/usr/bin/env python3
"""Finite sign/scale checks for the native two-coordinate lift reduction."""
from cmath import exp
from fractions import Fraction as Fr
from itertools import product
from math import ceil, gcd, pi, sqrt


def ev(x):
    return exp(2j*pi*(x % 1.0))


def D(nps, B, m):
    out = Fr(1)
    for p in nps:
        if m % p == 0:
            return Fr(0)
        out *= int((m-B) % p == 0)-Fr(1,p-1)
    return out


def P(nps, B, z):
    n=1
    for p in nps: n*=p
    out=1+0j
    for p in nps:
        if z%p==0: return 0j
        x=(pow(n//p,-1,p)*B*z)%p
        out*=ev(x/p)+1/(p-1)
    return out


def check_finite():
    cnt=0
    for nps in [(5,7),(7,17),(2,5,7),(3,7,17)]:
        n=1
        for p in nps: n*=p
        for B in [1,2,4,11]:
            if gcd(B,n)>1: continue
            for x in range(n):
                lhs=P(nps,B,x)
                rhs=sum(float(D(nps,B,z))*ev((z*x%n)/n) for z in range(n))
                assert abs(lhs-rhs)<1e-12
                cnt+=1
    return cnt


def Lcrt(s,t):
    return s*pow(s,-1,t)


def check_two_poisson():
    # Test (3) and (4) with Gaussians, using explicit transformed W_j.
    eq3=eq4=0
    for nps, (v,p,w,q) in [((5,7),(11,2,13,3)),((7,17),(13,3,19,2)),
                           ((2,5,7),(11,3,13,17))]:
        n=1
        for h in nps: n*=h
        s,t=v*p,w*q
        L=Lcrt(s,t)
        for H in [2.125,4.25]:
            aa,bb=H/s,H/t
            dd=aa*aa+bb*bb
            for nu,sign,which in product([1,2,3,11],[-1,1],[0,1]):
                if gcd(nu,n)>1:continue
                r,ell=(s,p) if which==0 else (t,q)
                long=r//ell
                lhs=sum(exp(-pi*(a/H)**2)*ev((sign*nu*a*pow(r,-1,n)%n)/n)
                        for a in range(-ceil(12*H),ceil(12*H)+1) if a%ell)
                lim=ceil(12*n*r/H)
                rhs=H*sum((int(m%ell==0)-1/ell)*exp(-pi*(H*m/(n*r))**2)
                          for m in range(-lim,lim+1) if m%n==nu and m%long==0)
                assert abs(lhs-rhs)<1e-11,(n,H,nu,sign,which,lhs,rhs)
                eq3+=1
            for B,j,bits in product([1,4,11],[-3,-1,0,1,5],[(0,0),(1,0),(0,1),(1,1)]):
                if gcd(B,n)>1:continue
                a=(v*p**bits[0])*(w*q**bits[1])
                assert (j*n*L)%(v*p**bits[0])==0 and (j*n*(1-L))%(w*q**bits[1])==0
                # Write m=m_0+a*k with small m_0, preserving j's sign.
                m0=(-j*n*L)%a
                radius=ceil(n*(abs(j)+12/min(aa,bb))/(a))+2
                lhs=sum(exp(-pi*((aa*(m0+a*k)/n)**2+(bb*((m0+a*k)/n+j))**2))
                        *float(D(nps,B,m0+a*k)) for k in range(-radius,radius+1))
                # W_j Gaussian Fourier profile
                rhs=0j
                for h in range(-ceil(12*a*sqrt(dd))-1,ceil(12*a*sqrt(dd))+2):
                    xi=h/a
                    hat=exp(-pi*(aa*bb*j)**2/dd-pi*xi*xi/dd)/sqrt(dd)*ev(bb*bb*j*xi/dd)
                    rhs+=hat*ev((-j*L*h%a)/a)*P(nps,B,(h*pow(a,-1,n))%n)/a
                assert abs(lhs-rhs)<2e-11,(n,H,B,j,bits,lhs,rhs)
                eq4+=1
    return eq3,eq4


def exact_inner():
    ie=crt=period=0
    for v,p,w,q in [(11,2,13,3),(13,3,17,5),(17,2,19,7),(17,7,23,11)]:
        s,t=v*p,w*q
        Q=s*t
        L=Lcrt(s,t)
        assert L%s==0 and L%t==1 and (1-L)%t==0
        H=min(v,w)//3
        freqs=set(a*t+b*s for a in range(-H,H+1) for b in range(-H,H+1)
                  if gcd(a,p)==1 and gcd(b,q)==1)
        for eta in range(-H*(s+t),H*(s+t)+1):
            # Exact short-center recombination and common real phase argument.
            xi=Fr(eta,Q)
            ie_coeff=0
            for beta,mu in [(1,1),(p,-1),(q,-1),(p*q,1)]:
                if eta%beta:continue
                a,h=Q//beta,eta//beta
                assert Fr(h,a)==xi
                for j in [-2,0,5]:
                    assert Fr(-j*L*h,a)==-j*L*xi
                    ie+=1
                ie_coeff+=Fr(mu,beta*a)
            assert ie_coeff==Fr(int(gcd(eta,p*q)==1),Q)
            if gcd(eta,p*q)!=1: continue
            # Compact dual lattice weights can be nonzero only for these terms.
            r0=-(L*eta//Q)
            count=0
            for r in range(r0-2,r0+3):
                a0=s*((1-L)*xi-r)
                b0=t*(L*xi+r)
                assert a0.denominator==b0.denominator==1
                assert a0*t+b0*s==eta
                assert (a0*t-eta)%s==(b0*s-eta)%t==0
                crt+=1
                if abs(a0)<=H and abs(b0)<=H:
                    count+=1
                    assert gcd(eta,Q)==1
            assert count==int(eta in freqs)
            period+=1
    return ie,crt,period


def endpoints():
    rows=[]
    for y,pi_,eta,d,j in product([266975,267177],[498325,498527],[61649,61851],
                                 [211499,215501],[0,1965]):
        q=pi_+eta
        s=q-d-j
        h=y+s+q-10**6
        rows.append((2*h-s,s-h,pi_-d-h,3*s+h-2*(y+s)))
    assert max(x[0] for x in rows)==3989
    assert min(x[1] for x in rows)==172445
    assert min(x[2] for x in rows)==110594
    assert max(x[3] for x in rows)==-8839
    return len(rows)


if __name__=='__main__':
    print(f"{check_finite()} finite outer Fourier / {check_two_poisson()} Gaussian Poisson "
          f"/ {exact_inner()} exact IE, CRT, angular supports / {endpoints()} scale corners")
