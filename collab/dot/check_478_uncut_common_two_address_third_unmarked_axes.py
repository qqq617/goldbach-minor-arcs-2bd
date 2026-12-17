from fractions import Fraction as F
from itertools import product
from math import gcd

rot=van=0
for p,D,C,n,B in product((3,5,7),(11*13,13*17),(2,4,6,8,9,13,17,21),
                          (-23,-7,1,3,11),(-17,-3,1,4,23)):
    if gcd(p* C,D)>1 or B%p==0:
        continue
    Q=p*C
    y=B*pow(D,-1,Q)%Q
    if C%p:
        # S_pc(p*n,y) has Ramanujan factor -1, and the CRT right
        # factor is S_c(n,B overline{D*p}); verify individual phases.
        pc=pow(C,-1,p)
        for x in range(1,Q):
            if gcd(x,Q)>1: continue
            xb=pow(x,-1,Q)
            rhs=(F(y*pc*pow(x%p,-1,p),p)
                 +F(n*(x%C)+B*pow(D*p,-1,C)*pow(x%C,-1,C),C))
            assert (F(p*n*x+y*xb,Q)-rhs).denominator==1
            rot+=1
    else:
        # Translate by Q/p; y unit at p makes the derivative nonzero.
        for x in range(1,min(30,Q)):
            if gcd(x,Q)>1: continue
            s=[(p*n*(x+j*C)+y*pow(x+j*C,-1,Q))%Q for j in range(p)]
            assert set(s)=={(s[0]+j*C)%Q for j in range(p)}
            van+=1

gram=0
for w,lam,x,y,z in product((2,3,4,5),(-2,-1,0,1,2),range(-3,4),range(-3,4),range(-3,4)):
    p=w*w      # exact rational symbolic sqrt(p) in the matrix identity
    m=F(w*lam,p+1)
    den=(p+1)*(1-m*m)
    inv=((1/den,-m/den),(-m/den,1/den))
    got=x*inv[0][0]*w*z+x*inv[0][1]*y
    expect=x*(w*z-m*y)/den
    assert got==expect
    gram+=1

bins=[]
for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in
                                 (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s
    for g in (f-1000,f):
        bins.append((s,g))
U,Zcut=443100,12000
out=[]
for side in ("raw_new","old_thick","old_thin"):
    mx=-10**9
    for s,g in bins:
        cross=g+5*s-Zcut-U
        VN=g+2*s
        assert 0<cross<VN and 3*s-Zcut>s and U>s
        for v in ((0,VN,cross) if side=="old_thin" else (0,VN)):
            beta=v-g-2*s
            T=min(U,g+5*s-Zcut-v) if side=="old_thin" else U
            assert T>s
            for X in (0,s,T):
                u=T-X
                C=min(X,s+max(0,X-2*s))
                for chi in (0,2000):
                    if side=="raw_new":
                        gain,delta,exc=5,0,max(0,1000000-chi-beta-X-5*s)
                    elif side=="old_thick":
                        gain,delta,exc=4,2,Zcut
                    else:
                        gain,delta,exc=4,2,max(0,1000000-chi-beta-X-3*s)
                    E=(64*(5*s-1000000+chi+beta+C+max(0,v+X-gain*s)-2*s)
                       +32*max(0,1000000-chi+u+delta*s-8*s)+14*exc)
                    mx=max(mx,E)
    out.append(mx)
assert out==[-14797056,-1591616,-1577196]
assert [x+381952 for x in out]==[-14415104,-1209664,-1195244]
print(rot,van,gram,out)
