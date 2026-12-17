from collections import Counter
from itertools import product
from math import gcd

def inv(a,n):
    return pow(a,-1,n) if n>1 else 0
def units(n):
    return [a for a in range(n) if gcd(a,n)==1]

r,s,t1,t2=17,19,23,29
L=r*s*t1*t2
dicts=split=gates=products=0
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
            assert val%(D//g)==c*δ%(D//g)
            assert (B0*Qs-δ)//(D//g)==As
            assert gp*(a*As+b*Qs)==Ap
            assert gp*(c*As+d*Qs)==Dp
            products+=1

mxA=-10**9; mxT=-10**9; mp={}
for h in (0,2750,24000):
    dm=min(43000,48500-2*h)
    mx=-10**9
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        T=443100
        for g in (f-1000,f):
            for zr,ze in ((0,0),(g,0),(0,g)):
                z=zr+ze
                for zu in (0,zr):
                    zw=zr-zu
                    for v,x,ch in product((0,g+2*s),(0,h,T),(0,2000)):
                        beta=v-g-2*s
                        ct=min(x,h+max(0,x-2*s))
                        base=(381952+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                               +32*max(0,1000000-ch+T-x-8*s-z)
                               +14*max(0,1000000-ch-beta-x-5*s-z))
                        align2=max(0,2*(v+h-4*s-zu)+x-zr-g,
                                      2*(v+h+x-6*s-g-zu))
                        non=max(0,v+h-4*s-zr-zu-2*ze,
                                  v+h+x+g-6*s-2*zr-zu-2*ze,
                                  h+g+x-4*s-2*zr-zu-2*ze,
                                  h+2*g+2*x-6*s-3*zr-zu-2*ze)
                        mxA=max(mxA,base+64*ze+32*align2)
                        mxT=max(mxT,base+64*ze)
                        mx=max(mx,base+96*ze+64*non+64*dm)
    mp[h]=mx
assert mp=={0:-124228,2750:-43840,24000:-43840}
assert mxA==mxT==-3348260
assert dicts>500 and split>1000 and gates>1000 and products>1000
print(dicts,split,gates,products,mp,mxA,mxT)