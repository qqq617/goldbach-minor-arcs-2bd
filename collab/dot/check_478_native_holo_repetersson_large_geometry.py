"""Exact gates and arithmetic for #478 true holomorphic re-Petersson large geometry."""
from itertools import product
from math import gcd
from random import Random

D = 10**6
BOX = (146161,147033,147325,499179,60769,147650)
errs=[]
for off in product((-5,5), repeat=6):
    a,b,c,pi,eta,s = [v+z for v,z in zip(BOX,off)]
    nu=a+b+c
    q=pi+eta
    f=nu-q+s
    h=nu+q+s-D
    r=2*s-h
    assert f+h==2*nu+2*s-D
    assert D+f+h-2*nu-2*s == 0 # exact physical critical ratio at top
    err4 = 3*(D+r-f+6400)-4*(D-s)
    Ymax = 2*s+r+3200
    Kmax = f+2*s
    Ymin = 2*s+144000
    beta2 = max(0,4*s-Ymin,r)
    old2=max(2*(lev-4*s)+max(0,Kmax-lev)+max(0,Ymax-lev)+f+beta2
              for lev in (0,s,2*s,3*s))
    # 4 x exponent: crude L1 and L2 against the smallest B_*^(3/2).
    smallB3=3*(D+144000-f)
    L1upper4=4*f+2*(D+r-f+6400-2*s)
    L2upper4=2*(D+f-144000)+4*3200
    errs.append((err4,old2,max(L1upper4,L2upper4)-smallB3,r-s))
mx=tuple(max(r[j] for r in errs) for j in range(4))
assert mx==(-33204,-113021,-1565945,-442), mx
print("corner numerators (B error/4e6, old/2e6, linear/4e6, R/S/1e6)",mx)

rng=Random(47817)
r,rp,s,t=5,7,11,13
p,Q1,Po=r*s,rp*s,r*rp
exact=shared=0
for _ in range(6000):
    l=rng.randint(1,80)
    C=r*t*l
    if gcd(C,Q1)!=1:
        continue
    B=C//r
    A=rng.randint(1,5000)
    if gcd(A,r*rp*s*t)!=1:
        continue
    g=rng.randint(1,80)
    if gcd(g,r*rp*s*t)!=1:
        continue
    h=rng.choice((-4,-3,-2,-1,1,2,3,4))
    x=rng.randint(1,C-1)
    if gcd(x,C)!=1:
        continue
    eps=rng.choice((-1,1))
    lam=g*A*(pow(Q1,-1,C)*x%C)+eps*C*pow(Po,-1,g)+C*g*rng.randint(-2,2)
    mu=s*pow(x,-1,C)+B*pow(h,-1,p)+C*s*rng.randint(-2,2)
    assert gcd(s,C)==1
    assert pow(((mu-B*pow(h,-1,p))*pow(s,-1,C)) % C,-1,C)==x
    J,rem=divmod(rp*lam*mu-A*g,B)
    assert rem==0 and J!=0
    assert (J*h-rp*lam)%r==0 and J*h-rp*lam!=0
    assert (h*mu-B)%s==0 and h*mu-B!=0
    d0=gcd(B,g)
    assert gcd(lam,g)==d0
    gp,bp,lp=g//d0,B//d0,lam//d0
    assert gcd(bp,gp)==1
    assert (bp-eps*rp*lp)%gp==0 and (J-eps*mu)%gp==0
    b=(bp-eps*rp*lp)//gp
    j=(J-eps*mu)//gp
    assert b and b*J==-A-eps*rp*lp*j
    assert A+eps*rp*lp*j
    # Unit hyperbola reduction allows arbitrary A powers shared with the auxiliary b.
    d1=gcd(lp,abs(b))
    assert A%d1==0
    d2=gcd(A//d1,abs(b)//d1)
    mod=abs(b)//(d1*d2)
    assert j%d2==0 and gcd(rp,mod)==1
    assert gcd(lp//d1,mod)==gcd(j//d2,mod)==1
    assert (eps*rp*(lp//d1)*(j//d2)+A//(d1*d2))%mod==0
    exact+=1;shared+=d0>1
assert exact>250 and shared>80,(exact,shared)
print("exact CRT/quotient checks",exact,"shared g,C",shared)
