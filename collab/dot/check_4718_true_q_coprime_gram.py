#!/usr/bin/env python3
"""Exact finite checks of true-Q coprime CRT/Poisson coefficients and margins."""
from itertools import product
from math import gcd, prod


def subset_div(ps):
    for bits in product((0,1), repeat=len(ps)):
        yes = [p for p,j in zip(ps,bits) if j]
        yield prod(yes), (-1)**len(yes), prod(p-1 for p in yes)


def trim(x):
    while len(x)>1 and x[-1]==0:
        x.pop()
    return x


def divide_monic(a,b):
    a = a[:]
    out = [0]*max(1,len(a)-len(b)+1)
    while len(a)>=len(b):
        d=len(a)-len(b)
        k=a[-1]
        out[d]=k
        for i,b_i in enumerate(b):
            a[i+d]-=k*b_i
        a.pop()
    return trim(out), trim(a or [0])


def phi_poly(n):
    poly={}
    for d in range(1,n+1):
        if n%d==0:
            f=[-1]+[0]*(d-1)+[1]
            for j,g in poly.items():
                if d%j==0:
                    f,rem=divide_monic(f,g)
                    assert rem==[0]
            poly[d]=f
    return poly[n]


def dft_coefficients():
    runs=0
    for ps in ((3,), (5,), (3,5), (5,7)):
        n=prod(ps)
        phi_n=prod(p-1 for p in ps)
        cyclo=phi_poly(n)
        units=[x for x in range(1,n) if gcd(x,n)==1]
        for B,q,j in product(units,units[:4],range(n)):
            f=[0]*n
            a=B*pow(q,-1,n)%n
            for z in units:
                terms=[(0,1)]
                for p in ps:
                    # Phase e_p(a z * (n/p)^-1) represented in e_n.
                    exponent=(n//p)*((a*z*pow(n//p,-1,p))%p)
                    terms=[(e,c) for e,c in terms]+[
                        (e+exponent,c*(p-1)) for e,c in terms]
                for e,v in terms:
                    f[(e-j*z)%n]+=v
            if gcd(j,n)==1:
                f[0]-=n*prod((p-1)*(q*j%p==B%p)-1 for p in ps)
            _,rem=divide_monic(f,cyclo)
            assert rem==[0], (n,B,q,j,phi_n,rem)
            runs+=1
    return runs


def ramanujan():
    runs=0
    for ps in ((3,5,7,11),(5,7,11,13)):
        Q=prod(ps)
        dd=list(subset_div(ps))
        for m in range(Q):
            assert sum(mu*(Q//k) for k,mu,_ in dd if m%(Q//k)==0) == prod(
                p*(m%p==0)-1 for p in ps)
            runs+=1
    return runs


def ie_and_short_fourier():
    runs=0
    for ps in ((3,5), (3,7,11)):
        n=prod(ps)
        phi_n=prod(p-1 for p in ps)
        ds=list(subset_div(ps))
        for B,m in product((i for i in range(1,n) if gcd(i,n)==1),range(n)):
            actual=gcd(m,n)==1
            lhs=actual*prod((p-1)*(m%p==B%p)-1 for p in ps)
            rhs=0
            for b,mu_b,phi_b in ds:
                for d,mu_d,_ in ds:
                    if m%b==B%b and m%d==0:
                        assert gcd(b,d)==1
                        rhs+=mu_b*((-1)**len(ps))*mu_d*phi_b
            assert lhs==rhs
            runs+=1
        p,p1=13,17
        pp=p*p1
        for e,_,_ in ds:
            assert gcd(e,pp)==1
            # Fourier support of product stays off the zero mode in any AP.
            residues={(e*(a*p1+a1*p))%pp for a in range(1,p)
                      for a1 in range(1,p1)}
            assert len(residues)==(p-1)*(p1-1)
            assert all(gcd(z,pp)==1 for z in residues)
            for offset in (0,1,3,p,pp-1):
                center=sum((p*((offset+e*j)%p==0)-1)*
                           (p1*((offset+e*j)%p1==0)-1) for j in range(pp))
                assert center==0
                runs+=1
    return runs


def corners():
    rows=[]
    for y,pi,eta,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi+eta
        sig=q-d-j
        h=y+sig+q-1000000
        rho=eta-j
        rows.append((sig-h-2*rho,sig+h-2*y,rho,2*h-sig,pi-d-(sig-h)))
    assert min(r[0] for r in rows)==48743
    assert max(r[1] for r in rows)==-8839
    assert min(r[2] for r in rows)==59684
    assert max(r[3] for r in rows)==3989
    assert min(r[4] for r in rows)==109773
    return len(rows)


if __name__=="__main__":
    print("Poisson DFT, Ramanujan, unit IE & gap, vertices:",
          dft_coefficients(),ramanujan(),ie_and_short_fourier(),corners())

