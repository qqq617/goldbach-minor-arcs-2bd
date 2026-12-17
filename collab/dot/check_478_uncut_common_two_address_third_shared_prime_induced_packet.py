from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,n):
    return pow(a,-1,n) if n>1 else 0
def units(n):
    return [a for a in range(n) if gcd(a,n)==1]
def mul(X,Y):
    a,b,c,d=X; e,f,g,h=Y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def adj(X):
    a,b,c,d=X
    return d,-b,-c,a
def det(X):
    a,b,c,d=X
    return a*d-b*c
def U(m):
    return 1,m,0,1

normal=lift=pair=over=0
for R,W,w in ((25,56,8),(49,72,9),(121,80,16),(13,100,25),
                  (35,108,12),(27,128,32),(49,60,15)):
    assert gcd(R,W)==1 and W%w==0
    N0=R*W; N=N0*w
    def tau(al):
        a=next(al+w*j for j in range(W) if gcd(al+w*j,W)==1)
        d=inv(a*R,W)
        return a,(a*R*d-1)//W,W,R*d
    T0=tau(1); M0=(R,T0[1],W*R,T0[3])
    assert det(M0)==R
    for x,y,z in product((-13,-1,1,6,17),(-9,0,8),(-3,0,7)):
        g=mul(U(x),mul((1,0,N0*y,1),U(z)))
        for M in (M0,adj(M0)):
            S=mul(mul(adj(M),g),M)
            assert all(a%R==0 for a in S)
            G0=tuple(a//R for a in S)
            assert G0[2]%N0==0 and det(G0)==1
            normal+=1
    for a in units(w):
        T=tau(a); G=mul(T,adj(T0))
        assert G[2]%N0==0 and mul(G,T0)==T
        # Both lift gauges use the same right positive diagonal, hence
        # the equality γ_a σ_0=σ_a has no rational phase.
        for b in units(w):
            H=mul(T,adj(tau(b)))
            assert (H[2]%N==0)==(a==b)
            pair+=1
        for m in (-11,-1,0,1,7):
            L=mul(mul(T,U(R*m)),adj(T))
            assert L[2]%N==0 and (L[3]-1)%N0==0
            lift+=1
    for yscale,x in product((F(1,3),F(1),F(5,2),F(11),F(35)),
                             (F(0),F(2,9),F(3,7),F(127,13),F(-191,19))):
        Y=1/(N0*yscale)
        y=3*Y/2
        ct=0
        for j in range(-int(yscale)-2,int(yscale)+3):
            c=j*N0
            d0=-(c*x).__floor__()
            for d in range(d0-4,d0+5):
                D=(c*x+d)**2+(c*y)**2
                if gcd(c,d)!=1 or not D or not Y<=y/D<=2*Y:
                    continue
                assert abs(c)<=1/Y and abs(c*x+d)<2
                ct+=1
        assert ct<=3*(1+2*int(yscale))
        over+=1

rows=((0,213700,443100,-1),(0,284400,443100,6000),
      (0,0,332800,-1),(0,0,404500,6000),
      (10000,220000,443100,-1),(10000,290000,443100,6000),
      (10000,0,340000,-1),(10000,0,410000,6000),
      (20000,228500,443100,-1),(20000,299200,443100,6000),
      (20000,0,347800,-1),(20000,0,419300,6000),
      (25000,232250,443100,-1),(25000,303000,443100,6000),
      (25000,0,352000,-1),(25000,0,423000,6000))
nums=[]
for U0,V,T,H in rows:
    mx=-10**9
    for a,b,c,p,e,s in product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        h=s if H<0 else H
        for g in (f-1000,f):
            assert g>=U0 and 0<h<2*s<T
            for zR,zE in ((U0,0),(U0,g-U0),(g,0)):
                z=zR+zE
                for v,zu,t,ch in product((0,V or g+2*s),(U0,zR),(0,h,T),(0,2000)):
                    zw=zR-zu
                    beta=v-g-2*s
                    ct=min(t,h+max(0,t-2*s))
                    K=(381952+64*zE+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                       +64*max(0,v+t-4*s-2*zE-zR-zu)
                       +32*max(0,1000000-ch+T-t-8*s-z)
                       +14*max(0,1000000-ch-beta-t-5*s-z))
                    mx=max(mx,K)
    nums.append(mx)
assert nums==[-58432,-74112,-183744,-72064,-212032,-317312,-222144,-328064,
              -84032,-99712,-183744,-97664,-84032,-93312,-126144,-104064]
assert (normal,lift,pair,over)==(630,330,852,175)
print(normal,lift,pair,over,nums)