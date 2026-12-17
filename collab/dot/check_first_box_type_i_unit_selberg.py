#!/usr/bin/env python3
"""Exact unit lift/two-step CRT, x-sample injection and Type I corner checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

def divs(n):
    return [d for d in range(1,n+1) if n%d==0]

def units(n):
    return [a for a in range(n) if gcd(a,n)==1]

def finite():
    lifts=crts=records=0
    for R,u,b in ((9,5,2),(15,7,2),(27,5,2),(35,11,2),(45,7,2),(63,11,4)):
        phi=len(units(R))
        for D in divs(R):
            R0=R//D
            C=Counter(x%R0 for x in units(R))
            assert C==Counter({y:phi//len(units(R0)) for y in units(R0)})
            assert F(phi,R*len(units(R0)))<=F(1,R0)
            lifts+=R0
            for Dp in divs(R0):
                R1=R0//Dp
                assert F(phi,R*len(units(R1)))<=F(1,R1)
                for x in units(R):
                    for z in units(u):
                        Xu=pow(b,-1,u)*z%u
                        Xr=pow(b,-1,R0)*x%R0
                        X=Xr+R0*((Xu-Xr)*pow(R0,-1,u)%u)
                        h,nu=D*Dp*2,D*Dp
                        assert (nu*h*z*pow(b,-1,u)*pow(R,-2,u)
                                -(nu//D)*(h//D)*Xu*pow(R0,-2,u))%u==0
                        assert (((nu*pow(u,-1,R))%R)//D*
                                (((x*h*pow(b,-1,R)*pow(u,-1,R))%R)//D)
                                -(nu//D)*(h//D)*Xr*pow(u,-2,R0))%R0==0
                        assert X%R1==pow(b,-1,R1)*x%R1
                        assert X%u==Xu
                        crts+=1
        A=2
        for lr in units(u*R):
            sample={}
            for g in range(1,R):
                d=u-lr*g
                if gcd(d,u*R)!=1 or gcd(g,R)!=1: continue
                x=A*g*pow(d,-1,R)%R
                assert x in units(R) and x not in sample
                sample[x]=g
                records+=1
    return lifts,crts,records

def powers():
    keys=["direct large bD rho2","direct second term", "ell mean first",
          "ell mean second", "axis sup relative sqrt(VH)"]
    mx={k:F(-3) for k in keys}
    for q,n,p,end in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                            map(F,(".262265",".26306")),(0,1)):
        sigma,f,h=q-p,n-p,2*q+n-p-1
        w=end*f
        z=h-(sigma+f)/2-2*w
        terms=(h-sigma/2-F(".0031"), z+(sigma+h+2*w-n-p)/2,
               z, z+(sigma+h+2*w-2*n)/2,(sigma+h)/2-n)
        for k,v in zip(keys,terms):
            mx[k]=max(mx[k],v)
    assert max(mx.values())<0
    return mx
if __name__=="__main__":
    print("Residue lift sizes, CRT incidence, actual x injectivity:", finite())
    print("Exact enclosing corners:",{k:float(v) for k,v in powers().items()})
