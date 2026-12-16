#!/usr/bin/env python3
"""Finite exact lifts, affine long-prime lock, and shape margins."""
from fractions import Fraction
from itertools import product
from math import gcd


def sample(A,u,r,ell,g):
    d=u-ell*g
    assert d>ell and gcd(ell*r,d)==1
    j=-A*pow(ell*r,-1,d)%d
    assert (A+ell*r*j)%d==0
    h=(A+ell*r*j)//d
    c=u*r
    X=r*j+g*h
    assert d*X==A*g+c*j
    return j,h,c,X,d


def exact_tests():
    runs=0
    affine=0
    A_values=(2,106,37*41,53*59)
    left=(11,17,19,23,29,31)
    right=(13,17,19,23,29,31)
    for A,d,dp,ell,ellp,g,gp in product(A_values,left,right,(1,2,3),(1,2,3),(1,2),(1,2)):
        r=7*47
        rp=5*43
        u=d+ell*g
        up=dp+ellp*gp
        if gcd(u*r,up*rp)!=1 or gcd(ell*r,d)!=1 or gcd(ellp*rp,dp)!=1:
            continue
        j,h,c,X,d0=sample(A,u,r,ell,g)
        jp,hp,cp,Xp,dp0=sample(A,up,rp,ellp,gp)
        n=c*cp
        delta=ell*c-ellp*cp
        assert delta!=0 and d==d0 and dp==dp0
        D0=r*rp*ell*ellp
        for v in (37,41,53,59):
            if gcd(n,v)!=1:
                continue
            B=X*cp-Xp*c
            k0=-B*pow(n,-1,v)%v
            for k in (k0-2*v,k0,k0+v):
                m=B+k*n
                P3=D0*k+rp*ellp*h-r*ell*hp
                assert D0*m-n*P3==A*r*rp*delta
                assert m%v==0
                assert (P3%v==0)==((A*delta)%v==0)
                if P3%v==0 or A%v==0:
                    affine+=1
                    assert (A*delta)%v==0
                runs+=1
    return runs,affine


def corners():
    rows=[]
    for y,pi,eta,d,j in product((266975,267177),(498325,498527),
                                (61649,61851),(211499,215501),(0,1965)):
        q=pi+eta
        sig=q-d-j
        h=y+sig+q-1000000
        rows.append((sig+h-2*y,2*h-sig,pi-d-(sig-h)))
    assert max(t[0] for t in rows)==-8839
    assert max(t[1] for t in rows)==3989
    assert min(t[2] for t in rows)==109773
    assert Fraction(8839,2)-3989==Fraction(861,2)
    return len(rows)


if __name__=="__main__":
    print("exact bilinear/CRT cases and affine locks:", *exact_tests())
    print("independent corners:", corners())

