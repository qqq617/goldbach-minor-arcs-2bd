"""Exact single/double collision readbacks tested on a signed unit grid."""
from cmath import exp
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, pi

@lru_cache(None)
def units(m):
    return tuple(x for x in range(m) if gcd(x,m)==1)

@lru_cache(None)
def e(m,x):
    return exp(2j*pi*(x%m)/m)

@lru_cache(None)
def S(m,a,b):
    return sum(e(m,a*x+b*pow(x,-1,m)) for x in units(m))

def R(m,a):
    return sum(e(m,a*x) for x in units(m))

local=0
for t in (3,5,7,11):
    for u,nu,beta,gamma in product(units(t),range(t),range(t),range(t)):
        lhs=sum(e(t,nu*l+beta*g+gamma*g*pow(u-l*g,-1,t))
                for l,g in product(units(t),range(t)) if (u-l*g)%t)
        rhs=S(t,nu,beta*u)*S(t,gamma,-nu)-R(t,gamma+beta*u)+R(t,nu)
        assert abs(lhs-rhs)<1e-8
        local+=1
assert local==15922

single=double=0
for u,t,s in ((11,3,5),(11,5,3),(13,3,7),(13,7,3)):
    r=t*s; c=u*r; m=u*s
    it=pow(t,-1,m); its=pow(t,-1,s); iru=pow(r,-1,u)
    for B in (-r,-7,-3,-1,0,1,3,5,7,15,33):
        pinned=tuple(b for b in units(r) if (b*u*u+B)%r==0)
        bt=tuple(b for b in units(r) if (b*u*u+B)%t==0)
        rows=[]
        for n in range(c):
            if gcd(n,r)>1:
                continue
            factor=S(m,-n*it%m,B*it%m)
            rows.append((n,r*S(u,n*iru%u,-B*iru%u),
                         tuple((b,-t*factor*S(s,n*its%s,b*its%s)) for b in bt)))
        # Test point profiles, so arbitrary signed/complex W_g and W_l follow by
        # linearity, including signed translates l=ell_0+j and local zero rows.
        for l,g in product((-t,-s,-1,0,1,s,t,2*t,u+1),(-2,-1,1,2)):
            l1=sum(e(c,-n*l)*e(r,-b*g)*cf
                   for n,_,cs in rows for b,cf in cs)/(c*r)
            l2=sum(e(c,-n*l)*e(r,-b*g)*cf
                   for n,cf,_ in rows for b in pinned)/(c*r)
            v1=v2=0j
            d=u-l*g
            if gcd(l,u)==1 and B%t:
                x=0j
                if d%s:
                    x+=e(m,B*g*pow(t*d,-1,m))
                if l%s:
                    x+=e(m,-B*pow(t*l,-1,m))/s
                x-=(1+1/s)*R(s,B)/s*e(u,-B*pow(s*t*l,-1,u))
                v1=-R(t,l)/t*e(t,B*g*pow(u*u*s,-1,t))*x
            if gcd(l,u)==1 and gcd(B,r)==1:
                v2=R(r,l)/r*e(u,-B*pow(r*l,-1,u))*e(r,B*g*pow(u*u,-1,r))
            assert abs(l1-v1)<1e-8
            assert abs(l2-v2)<1e-8
            single+=1
            double+=1
assert (single,double)==(1584,1584)

C=tuple(product(*(tuple(map(F,p)) for p in (
    (".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),
    (".062450",".062500"),(".062450",".062500")
))))
M={}
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; Rr=po-d; I=ei-j+pi-d; S0=J+Rr
    FF=n-P; H=P+I+S0+n-1; K=H+I; target=2*n+2*I+S0
    def row(name,W,L,mu,E,C0,lam):
        base=W+(L+mu+E)/2+I-target
        cur=(base+C0,base+I+(K-lam)/2)
        M[name]=tuple(map(max,zip(M.get(name,(-100,-100)),cur)))
    for name,t,s in (("p",J,Rr),("R",Rr,J)):
        row("ordinary-match-"+name,0,2*n+s,0,2*H,n+S0,0)
        row("ordinary-free-s-"+name,0,2*n,0,2*H,n+t,0)
        row("ordinary-mark-s-"+name,s,2*n,0,H if name=="p" else 2*H-J,n+t,s)
    row("thin-match",0,2*n+S0-J,0,2*H,n+S0,0)
    row("thin-match-k",J,2*n+Rr-J,0,2*H-J,n+Rr,J)
    row("thin-match-k-ell",J-Rr,2*n+Rr-J,FF,2*H-J,n+Rr,J)
    for x in (0,1):
        W=x*Rr
        row("thin-free-"+str(x),W,2*n,0,H if x else 2*H,n+J,W)
        row("thin-free-k-"+str(x),W+J,2*n-J,FF,H if x else 2*H-J,n,W+J)
    row("double-units",0,2*n,0,2*H,n+S0,0)
    row("double-thin",0,2*n,0,2*H,n+S0,0)
    row("double-thin-k",J,2*n-J,0,2*H-J,n+Rr,J)
assert tuple(map(max,zip(*M.values())))==tuple(map(F,("-.0273575","-.0134475")))
assert M["thin-match-k"]==tuple(map(F,("-.0872375","-.0446975")))
assert M["thin-free-k-1"]==tuple(map(F,("-.269840","-.0759475")))
assert M["double-thin-k"]==tuple(map(F,("-.237330","-.194790")))
print(local,single,double,len(C),tuple(map(max,zip(*M.values()))))
