"""Check the change of modulus in the second square with a right marker."""
from itertools import product
from math import gcd,lcm
from fractions import Fraction as Q
from collections import Counter


def phases():
    count=common=shared=0
    for u,r,d in product(range(2,18),range(2,18),range(1,18)):
        if d==u or gcd(d,u*r)!=1:continue
        for g in range(1,abs(u-d)+1):
            if (u-d)%g:continue
            b=gcd(g,r)
            v=r//b
            w=g//b
            c=u*v
            x=pow(v,-1,w)
            assert gcd(w,c)==1 and (d-c*x)%w==0
            y=(d-c*x)//w
            assert gcd(y,c)==1
            for s,t in product(range(2,10),repeat=2):
                if gcd(s*t,u*r)>1:continue
                m=gcd(s,t)
                L=lcm(s,t)
                h,j=3,-2
                k=h*(t//m)-j*(s//m)
                assert k*s*t==(h*t-j*s)*L
                raw=g*(h*pow(d*s,-1,u*r)-j*pow(d*t,-1,u*r))
                out=k*pow(y*L,-1,c)
                assert (raw-b*out)%(u*r)==0
                count+=1
                common+=int(b>1)
                shared+=int(b>1 and m>1)
    assert shared>0
    print('two inverse phases',count,'nontrivial b',common,'also m>1',shared)


def poisson():
    count=lift=0
    for u,v,w in product(range(2,14),range(2,12),range(1,10)):
        c=u*v
        if gcd(v,w)!=1 or gcd(35,c)!=1:continue
        x=pow(v,-1,w)
        for j in (-5,0,2,7):
            B=11
            lhs=Counter((j*(c*x+w*y)+w*B*pow(y*35,-1,c))%(c*w)
                        for y in range(c) if gcd(y,c)==1)
            rhs=Counter((j*x*c+w*(j*y+B*pow(35,-1,c)*pow(y,-1,c)))%(c*w)
                        for y in range(c) if gcd(y,c)==1)
            assert lhs==rhs
            count+=1
            lift+=int(gcd(c,w)>1)
    print('complete residue sums',count,'new nonunits',lift)


def norms():
    count=0
    for s,t,H in product(range(7,24),range(7,24),[2,5,8]):
        m=gcd(s,t)
        ss=s//m
        tt=t//m
        weight=Counter(a*tt-b*ss for a,b in product(range(-H,H+1),repeat=2)
                       if a*b!=0)
        assert max(weight.values())<=1+2*H//max(ss,tt)
        K=1
        while K<=2*H*max(ss,tt):
            bound=(1+2*H//max(ss,tt))*(2*H)*(1+4*K//ss)
            assert sum(z*z for k,z in weight.items() if K<=abs(k)<2*K)<=bound
            count+=1
            K*=2
    print('difference column blocks',count)


def exponents():
    count=0
    for n,s,q in product(range(350,471,5),range(150,281,5),range(530,563,4)):
        n,s,q=(Q(x,1000) for x in (n,s,q))
        f=n+s-q
        h=n+s+q-1
        if not(0<f and 7*s/25<=h<s):continue
        for b,g,p in [(Q(0),f,Q(0)),(f/2,f/4,s/3),(f,Q(0),s)]:
            level=3*s-p-b
            K=h+s-p
            J=g+s-b
            assert J+K-level==g+h-s
            assert 1+J+K-(2*s-p)-2*(n+s-b)==g+b-f
            base=(g+3*s-b-p)+(n+s-p/2-g)+J/2+h-2*n-3*s
            price=2*base+max(0,Q(1,2)-level)+max(0,J+K-level)+max(0,p+h-s)
            price+=Q(7,32)*(f-g-b)
            main=n+6*s+q-2+max(0,Q(1,2)-3*s)+max(0,2*n+s-1)
            assert price<=main-3*b-p
            if not b and not p and g==f:assert price==main
            count+=1
    print('spectral exponent checks',count)


def finite():
    phases()
    poisson()
    norms()
    exponents()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(475,'RightLevelLift')
