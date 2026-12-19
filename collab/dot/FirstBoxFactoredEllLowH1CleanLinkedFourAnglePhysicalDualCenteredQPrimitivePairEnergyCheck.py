from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

def E(x,m):
    return exp(2j*pi*x/m)
def units(m):
    return [x for x in range(m) if gcd(x,m)==1]
def chi3(x):
    return [0,1,-1][x%3]
def chi5(x):
    return [0,1,-1,-1,1][x%5]
def one(x):
    return 1
cases=[(6,3,chi3),(15,3,chi3),(21,3,chi3),(9,3,chi3),
       (10,5,chi5),(15,5,chi5),(25,5,chi5),(35,5,chi5),
       (6,1,one),(9,1,one),(30,1,one),(18,1,one)]
def mobius(x):
    y=x;s=1
    for p in range(2,x+1):
        if y%p:continue
        y//=p;s=-s
        if y%p==0:return 0
    return s
G=0;Z=0;L=0;H=0
for d,c,chi in cases:
    UU=units(d)
    tau=sum(chi(v).conjugate()*E(v,d) for v in UU)
    ih=d//c
    model=0 if gcd(ih,c)>1 else mobius(ih)*chi(ih).conjugate()*(1 if c==1 else sum(chi(v).conjugate()*E(v,c) for v in units(c)))
    assert abs(tau-model)<1e-11
    G+=1
    nu=[j for j in range(-7,8) if j and gcd(j,d)==1]
    b=lambda n:complex(1+abs(n)/13,n/11)
    for U,w in product(UU,UU):
        A=sum(sum(b(n)*E(U*n*v*w,d) for n in nu)*chi(v).conjugate() for v in UU)
        B=tau*chi(U*w)*sum(b(n)*chi(n) for n in nu)
        assert abs(A-B)<1e-9
        Z+=1
for active in range(1,16):
    S=[3,5,7,11]
    D=prod(S[j] for j in range(4) if active>>j&1)
    for z,R,X in product(range(min(D,19)),[2,7,13,21],[3,8,16]):
        V=[(r,x) for r in range(-R,R+1) for x in range(-X,X+1)
           if gcd(r,x)==1 and (r-z*x)%D==0]
        for i,(r,x) in enumerate(V):
            for rp,xp in V[i+1:]:
                det=r*xp-rp*x
                assert det%D==0
                assert det or (r==-rp and x==-xp)
                L+=1
for groups in [(0,1,2,3),(0,1,0,3),(0,1,0,1),(0,1,2,1)]:
    for hot in product((0,1),repeat=4):
        m=len(set(groups))
        s=len({p for p,on in zip(groups,hot) if on})
        h=4-sum(hot)
        assert m-h<=4 and m-h-s<=0
        H+=1
S,K,B,b,J,W,X,F1=(F(s,10000) for s in (3000,1525,2901,54,275,2900,4510,1340))
L0=S-K;U=b+2*S-B;E0=3*S-U;alpha=X-K-U
N=S+(alpha+L0)/2-b-B
M=max(F(0),E0-F1-X)
result=N-(W+J)/4+max(M,W-2*L0)/2
old=(S-F1-K)/2-2*b
assert result==F(-381,40000) and old==F(-81,20000)
assert result<F(-54,10000)<old
print(dict(inducing=G,eigenvalue=Z,lattice=L,harmonic=H),result,old)
