from collections import Counter
from fractions import Fraction as F
from math import gcd
from random import Random

rng=Random(918714)
roots=0
nonunit_k=0
k_divides_J=0
shared_deltae=0
neg_j=0
complete=0
signed_zero=0
for trial in range(8400):
    r,s,t1,t2=rng.sample((11,13,17,19,23,29),4)
    P=s*t2; D=r*t1
    j=rng.choice((-1,1))*rng.randint(1,90)
    n=rng.choice((-1,1))*rng.randint(1,90)
    k=rng.choice((-1,1))*rng.randint(1,18)
    jp=j+k*n
    e,d,delta,b=(rng.randint(1,18) for _ in range(4))
    Ae=rng.randint(1,700)
    if gcd(j,n)>1 or not jp or gcd(D*P,e*d*delta*b*k*Ae)>1 or gcd(j,D)>1 or gcd(jp,P)>1:
        continue
    J,kap,Jp=e*j,e*n,e*jp
    g0=gcd(J,Jp)
    assert gcd(g0,kap)==e==gcd(J,kap)
    A_b=e*d*Ae
    sg=1 if j>0 else -1
    Q=P*abs(j); qf=t2*abs(j)
    K=pow(k,-1,P)+P*rng.randint(-3,3)
    x=n+j*K
    assert gcd(x,Q)==1 and (k*x-jp)%Q==0
    f0=-Ae*pow(x*t1,-1,qf)%qf
    f=f0+qf*rng.randint(-5,5)
    assert (Ae+n*t1*f)%j==0
    h20=(Ae+n*t1*f)//j
    W=d*t1*f
    h2=d*h20
    Wp=W+k*h2
    assert Wp%t2==0 and J*Wp-Jp*W==k*A_b
    for f1 in (f-1,f+1,f+rng.randint(-qf,qf)):
        orig=(Ae+n*t1*f1)%j==0 and (t1*f1+k*((Ae+n*t1*f1)//j))%t2==0
        assert orig==((x*t1*f1+Ae)%qf==0)

    h=rng.choice((-1,1))*rng.randint(1,min(r,s)-1)
    vr=(-h*b*W*pow(delta*J,-1,r))%r
    vs=(-h*b*Wp*pow(delta*Jp,-1,s))%s
    v=vr+r*((vs-vr)*pow(r,-1,s)%s)
    z=(delta*J*v+h*b*W)//r
    assert (delta*J*v+h*b*W)%r==0
    assert (delta*Jp*v+h*b*Wp)%s==0
    mod=s*abs(j)
    z0=-h*b*(A_b//e)*pow(r*x,-1,mod)%mod
    assert z%mod==z0
    de=delta*e
    beta=pow(r*s,-1,de) if de>1 else 0
    if 2*beta>=de:
        beta-=de
    assert -de<=2*beta<de and (1-r*s*beta)%de==0
    Lb=(1-r*s*beta)//de
    for z1 in (z0,z0+mod,z0-2*mod):
        y=(r*z1-h*b*W)//j
        assert (r*z1-h*b*W)%j==0
        t=(-beta*y)%de if de>1 else 0
        assert (y+r*s*t)%de==0
        v1=(y+r*s*t)//de
        assert v1%(r*s)==v
        assert (F(v,r*s)-F(Lb*z1,s*j)+F(h*b*W*Lb,r*s*j)).denominator==1

    ell=rng.randint(-4,4)
    Theta=d*h*b*Lb*t1*t2+ell*r*s
    assert gcd(Theta,r*s)==1
    exponent_old=F(Lb*z0,s*j)+F(ell*f0,t2*j)
    exponent_new=F(-sg*Ae*Theta*pow(D*x,-1,Q),Q)
    assert (exponent_old-exponent_new).denominator==1
    roots+=1
    nonunit_k+=gcd(k,j)>1
    k_divides_J+=abs(k)>1 and J%k==0 and j%k==0
    shared_deltae+=gcd(delta*e,j)>1
    neg_j+=j<0
    if trial<600:
        for nu in (0,-9,3):
            terms=Counter((nu*u-sg*Ae*Theta*pow(D*(u+j*K),-1,Q))%Q
                          for u in range(Q) if gcd(u+j*K,Q)==1)
            simple=Counter((nu*y-sg*Ae*Theta*pow(D*y,-1,Q)-nu*j*K)%Q
                            for y in range(Q) if gcd(y,Q)==1)
            assert terms==simple
            assert (F(-nu*j*K,Q)-F(-sg*nu*K,P)).denominator==1
            complete+=1
            signed_zero+=nu==0

assert roots>900 and nonunit_k>110 and k_divides_J>40
assert shared_deltae>180 and neg_j>400 and complete>120 and signed_zero>40
print("root and Qf cases",roots,"k nonunit",nonunit_k,"k divides J and j",k_divides_J,
      "delta·e shares j",shared_deltae,"negative j",neg_j)
print("signed complete CRT cases",complete,"zero",signed_zero)
