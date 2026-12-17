from collections import Counter
from itertools import product
from math import gcd

def inv(a,n):
    return pow(a,-1,n) if n>1 else 0
def units(n):
    return [a for a in range(n) if gcd(a,n)==1]

r,s,t1,t2=17,19,23,29
L=r*s*t1*t2
dicts=split=gates=products=proper_periods=0
for cE,k0,j in product((1,4,8,9,12,25,49),(2,3,5,6,7,12,13,25,49),range(1,15)):
    if gcd(j,cE)>1:
        continue
    raw=cE*k0
    gj=gcd(raw,j)
    K=raw//gj; Ks=K//cE
    assert Ks==k0//gcd(j,k0)
    jp=j//gj
    rho=inv(L,raw)  # fixed legitimate unit at the entire original period
    eta={}
    for alpha in units(cE):
        x=(-jp*(rho+alpha*Ks))%K
        alpha_new=gj*alpha%cE
        assert x==(-jp*(rho+alpha_new*Ks))%K
        assert (-j*(rho+alpha*k0))%raw==gj*x
        assert gcd(x,Ks)==1 and x not in eta
        eta[x]=alpha
    assert len(eta)==len(units(cE))
    gcdcounts=Counter(gcd(x,K) for x in eta)
    for gam,cnt in gcdcounts.items():
        assert cE%gam==0 and gcd(gam,Ks)==1 and cnt<=cE//gam
    dicts+=1
    sample=list(eta)[::max(1,len(eta)//7)]
    for Ares,Ares2 in product(sample,repeat=2):
        for n in (-11,-2,-1,1,2,11):
            c=cE*cE*L*n
            if c*Ares*Ares2%K==0:
                assert c%K==0
                gates+=1
    for theta,a0,t in product((31,37,41,43,143),sample,(-3,-1,0,1,3)):
        if gcd(theta,L*cE)>1:
            continue
        A=a0+K*t
        D=K*theta
        gK=gcd(A,K)
        gth=gcd(A,theta)
        g=gcd(A,D)
        assert g==gK*gth and gcd(gK,gth)==1 and g==gcd(a0,K)*gth
        K1=K//gK; q=theta//gth
        assert D//g==K1*q
        B0=A//g
        assert all(((A//g+K1*b)*g-a0)%K==0 for b in (-4,-1,0,2,8))
        split+=1
        c=cE*cE*L
        d=-(c*A//D)+1
        while gcd(c,d)>1:
            d+=1
        a=inv(d,c)
        b=(a*d-1)//c
        for thp,ap0 in product((13,31,47,53),sample):
            if gcd(thp,L*cE)>1:
                continue
            Ap=ap0+K
            Dp=K*thp
            gp=gcd(Ap,Dp)
            delta=(a*A+b*D)*Dp-(c*A+d*D)*Ap
            if delta==0:
                continue
            assert delta%(g*gp)==0 and (delta+c*A*Ap)%K==0
            δ=delta//(gg:=g*gp)
            D1=(c*A+d*D)//g
            Qs=(-c*Ap+a*Dp)//gp
            As=(d*Ap-b*Dp)//gp
            val=D1*Qs
            Dp0=Dp//gp
            assert val==D//g*Dp0+c*δ
            assert gcd(D//g,S0:=r*s)==1
            assert val%S0==(D//g)*Dp0%S0!=0
            gpK=gcd(Ap,K)
            gpth=gp//gpK
            m0=(D//g)*(K//gpK)
            assert gcd(m0,S0)==gcd(gpth,S0)==1
            hpm=5 # fixed unit coefficient for replay of the signed h' gate
            hprime=(thp*inv(hpm,S0))%S0
            if hprime>S0//2:
                hprime-=S0
            assert val%m0==c*δ%m0
            rhs=m0*hpm*hprime*inv(gpth,S0)%S0
            assert val%S0==rhs!=0
            newperiod=m0*S0
            crt=(c*δ+(rhs-c*δ)*inv(m0,S0)*m0)%newperiod
            assert val%newperiod==crt
            if 1<gpK<K:
                assert m0>D//g
                proper_periods+=1
            assert (B0*Qs-δ)//(D//g)==As
            assert gp*(a*As+b*Qs)==Ap
            assert gp*(c*As+d*Qs)==Dp
            products+=1


from fractions import Fraction
from random import Random

def raw_corners(vertices,mixed=True):
    out=[-10**12]*3
    T=443100
    for a,b,c,p,eta,s in product(*[(a-5,a+5) for a in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-eta+s
        for g in (f-1000,f):
            for zr,ze in ((0,0),(g,0),(0,g)) if mixed else ((0,0),(g,0)):
                z=zr+ze
                for zu in (0,zr):
                    zw=zr-zu
                    for v,ch,(h,d) in product((0,g+2*s),(0,2000),vertices):
                        assert 0<=h<2*s<T+d
                        beta=v-g-2*s
                        for x in (0,h,2*s,T+d):
                            ct=min(x,h+max(0,x-2*s))
                            base=(381952-128*d+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                                  +32*max(0,1000000-ch+T-x-8*s-z)
                                  +14*max(0,1000000-ch-beta-x-5*s-z))
                            align=max(0,2*(v+h-4*s-zu)+x-zr-g,
                                        2*(v+h+x-6*s-g-zu))
                            non=max(0,v+h-4*s-zr-zu-2*ze,
                                      v+h+x-6*s-zr-zu-2*ze,
                                      h+g+x-4*s-2*zr-zu-2*ze,
                                      h+g+2*x-6*s-2*zr-zu-2*ze)
                            rows=(base+64*ze,base+64*ze+32*align,base+96*ze+64*non)
                            out=[max(x,y) for x,y in zip(out,rows)]
    return tuple(out)

# Independently replay the fixed and exceptional d,e inequalities on true T*.
rng=Random(708194)
for trial in range(20000):
    s=rng.randint(147645,147655); chi=rng.randint(0,2000)
    d=rng.randint(0,44000); e=rng.randint(0,40000); z=rng.randint(0,28251)
    x=rng.randint(0,443100+d-e)
    uB=rng.randint(0,443100+d-e-x)
    beta=-rng.randint(0,323561)
    fixed=max(0,1000000-chi-d-e+uB-8*s-z)
    exc=max(0,1000000-chi-2*e-beta-x-5*s-z)
    assert fixed<=max(0,1000000-chi+443100-x-2*e-8*s-z)<=max(0,1000000-chi+443100-x-8*s-z)
    assert exc<=max(0,1000000-chi-beta-x-5*s-z)
    assert x<=443100+d

wedge=[(0,0),(38000,0),(0,44000),(16400,44000),(38000,800)]
splice=[(0,0),(24500,0),(0,3100),(24500,27600)]
assert all(0<=h<=38000 and 0<=d<=44000 and 2*h+d<=76800 for h,d in wedge+splice)
assert all(d<=h+3100 for h,d in splice)
assert raw_corners(wedge)==(-2541824,-2541824,-40064)
assert raw_corners(splice)==(-3339260,-3339260,-52864)
assert max(raw_corners(wedge,False))==-40064
print("CRT:",dicts,split,gates,products,proper_periods)
print("wedge:",raw_corners(wedge),"splice:",raw_corners(splice),"denominator",256000000)
assert dicts>500 and split>1000 and gates>1000 and products>1000 and proper_periods>1000
