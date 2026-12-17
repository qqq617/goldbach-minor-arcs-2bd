from fractions import Fraction as F
from itertools import product
from math import gcd


def mat(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))


def det(A):
    return A[0][0]*A[1][1]-A[1][0]*A[0][1]


def inv(A):
    d = det(A)
    return ((F(A[1][1],d),-F(A[0][1],d)),(-F(A[1][0],d),F(A[0][0],d)))


def sc(c, A):
    return tuple(tuple(c*a for a in t) for t in A)


def gam(A, N):
    return det(A)==1 and all(F(a).denominator==1 for t in A for a in t) and A[1][0]%N==0


def W(N, d):
    s=N//d
    assert N==s*d and gcd(s,d)==1
    Db=pow(d,-1,s) if s>1 else 0
    Sb=(1-d*Db)//s
    A=((d,-Sb),(N,d*Db))
    assert det(A)==d
    return A

local=matrices=gram=0
for p,C in product((2,3,5,7),range(2,51)):
    Q=p*C
    for A,B in ((-5,3),(0,4),(3,-4),(7,0)):
        one=[0]*C
        two=[0]*C
        for x in range(1,Q):
            if gcd(x,Q)==1:
                assert pow(x,-1,Q)%C==pow(x%C,-1,C)
                one[(A*x+B*pow(x,-1,Q))%C]+=1
                local+=1
        for y in range(1,C):
            if gcd(y,C)==1:
                two[(A*y+B*pow(y,-1,C))%C]+=p-int(C%p!=0)
        assert one==two

for P,r,m in ((3,5,7),(5,7,11),(7,11,13),(5,13,18),(11,13,30),(13,17,42)):
    q0=r*m
    q=P*q0
    wr=W(q,r)
    wp=W(q,P)
    wz=W(q,r*P)
    wr0=W(q0,r)
    a=((P,0),(0,1))
    assert gam(mat(wp,inv(a)),q0)
    assert gam(sc(F(1,P),mat(wp,wp)),q)
    assert gam(mat(mat(wr,wp),inv(wz)),q)
    assert gam(mat(mat(wp,wr),inv(wz)),q)
    assert gam(mat(wr,inv(wr0)),q0)
    assert gam(mat(mat(mat(a,wr),inv(a)),inv(wr0)),q0)
    matrices+=6

# Verify the actual bilinear inverse-Gram contraction with a P-unit
# right index (zero second base lift), both sesquilinear sign conventions
# are the same algebra because the Gram is real.
for w,lam,x,y,z in product((2,3,4,5),(-2,-1,0,1,2),range(-3,4),range(-3,4),range(-3,4)):
    P=w*w   # rational model of sqrt(P), independent of the matrix tests
    mm=F(w*lam,P+1)
    G=sc(P+1,((1,mm),(mm,1)))
    Gi=inv(G)
    got=x*Gi[0][1]*z+w*y*Gi[1][1]*z
    expect=(w*y-mm*x)*z/((P+1)*(1-mm**2))
    assert got==expect
    gram+=1

scales=[]
for a,b,c,pi,eta,s in product(*[(x-5,x+5) for x in
                                 (146161,147033,147325,499179,60769,147650)]):
    f=a+b+c-pi-eta+s
    for g in (f-1000,f):
        scales.append((s,g))
T=443100
R=[]
for zeta,omega,level,shift in ((1,1,0,0),(0,1,0,1),(0,2,0,0),(0,2,0,0),(0,2,1,0)):
    mx=-10**9
    for s,g in scales:
        for v in (0,g+2*s):
            beta=v-g-2*s
            end=T-2*s
            for x in (shift*s,end,(1+shift)*s):
                if not shift*s<=x<=end:
                    continue
                u=T-x
                C=min(x-shift*s, s+max(0,x-(2+shift)*s))
                for chi in (0,2000):
                    E=(64*(5*s-1000000+chi+beta+C+max(0,v+x-(4-level)*s)-omega*s)
                       +32*max(0,1000000-chi+u+(2-zeta)*s-8*s)
                       +14*max(0,1000000-chi-beta-x-5*s+(2-zeta)*s))
                    mx=max(mx,E)
    R.append(mx)
assert R==[-4670670,-7325310,-7328280,-7328280,-5517886]
assert [x+381952 for x in R]==[-4288718,-6943358,-6946328,-6946328,-5135934]
print(local,matrices,gram,R)
