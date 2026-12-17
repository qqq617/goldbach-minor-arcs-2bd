"""Integer, prime-power and phase checks for full #478 re-Petersson chart."""
from random import Random
from math import gcd

rng=Random(4782107)
r,rp,s,t=5,7,11,13
p,Q1,Po=r*s,rp*s,r*rp
tau=r*pow(r,-1,s)
seen_plus=seen_minus=high_g=high_A=primepow_r=primepow_g=nonunit_brs=tests=0
for i in range(15000):
    C=r*t*rng.randint(1,150)
    if gcd(C,Q1)!=1: continue
    B=C//r
    A=rng.randint(1,80000)
    g=rng.randint(1,110)
    if gcd(A,r*rp*s*t)>1 or gcd(g,r*rp*s*t)>1: continue
    x=rng.randint(1,C-1)
    if gcd(x,C)>1: continue
    eps=rng.choice((-1,1))
    h=rng.choice((-4,-3,-2,-1,1,2,3,4))
    u,Hh=pow(Po,-1,g),pow(h,-1,p)
    D1=(Po*u-1)//g
    lam=(g*A*pow(Q1,-1,C)*x+eps*C*u)%(C*g)+C*g*rng.randint(-4,4)
    mu=(s*pow(x,-1,C)+B*Hh)%(C*s)+C*s*rng.randint(-4,4)
    b,rem=divmod(B-eps*rp*lam,g)
    assert rem==0 and b!=0 and gcd(t,b)==1
    J,rem=divmod(rp*lam*mu-A*g,B)
    assert rem==0 and J!=0
    assert (J*h-rp*lam)%r==0 and J*h-rp*lam!=0
    assert (h*mu-B)%s==0 and h*mu-B!=0
    assert (b+B*D1+eps*A*pow(s,-1,C)*x)%C==0
    assert (b*mu+eps*A)%B==0 and gcd(mu,B)==1
    d0=gcd(g,B)
    assert gcd(g,lam)==d0 and gcd(b,B)==gcd(b,lam)==gcd(A,B)
    j0,rem=divmod(J-eps*mu,g)
    assert rem==0 and b*J==-A-eps*rp*lam*j0
    assert eps*b*mu==-A-B*j0
    # Full CRT -- possible nonunit b at either right long prime.
    U,V=rp*lam+eps*g*b*tau,eps*j0+b*Hh
    assert (U*V+A)%(abs(b)*p)==0
    # Reverse, using only the chart variables.
    xinv=(pow(s,-1,C)*(mu-B*Hh))%C
    assert gcd(xinv,C)==1 and pow(xinv,-1,C)==x
    assert (-eps*j0+D1*mu-(b+B*D1)*Hh)%r==0
    assert (lam-g*A*pow(Q1,-1,C)*pow(xinv,-1,C)-eps*C*u)%(C*g)==0
    assert (mu-s*xinv-B*Hh)%(C*s)==0
    # Primitive hyperbola density corners, keeping d0 shared with b.
    a1=gcd(d0,b)
    assert A%a1==0
    lp=lam//d0
    q=abs(b)//a1
    assert gcd(d0//a1,q)==1
    k1=gcd(lp,q)
    assert k1==gcd(A,B)//a1 and A%(a1*k1)==0
    k2=gcd(A//(a1*k1),q//k1)
    q0=q//(k1*k2)
    assert j0%k2==0
    assert gcd(lp//k1,q0)==gcd(j0//k2,q0)==1
    assert (eps*rp*(d0//a1)*(lp//k1)*(j0//k2)+A//(a1*k1*k2))%q0==0
    tests+=1
    seen_plus+=eps==1
    seen_minus+=eps==-1
    high_g+=d0>1
    high_A+=gcd(A,B)>1
    primepow_r+=B%r==0
    primepow_g+=any(g%(pp*pp)==0 and B%(pp*pp)==0 for pp in (2,3))
    nonunit_brs+=gcd(b,p)>1
print(tests,seen_plus,seen_minus,high_g,high_A,primepow_r,primepow_g,nonunit_brs)
assert min(seen_plus,seen_minus,high_g,high_A,primepow_r,primepow_g,nonunit_brs)>0
