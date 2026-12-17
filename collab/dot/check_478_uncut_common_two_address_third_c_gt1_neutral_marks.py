from fractions import Fraction as F
from itertools import product
from math import gcd

# All geometric outside multipliers are characters of the indicated
# unit class. Check the integer arguments, not a selected χ.
phase=0
for p,s,dk,c,J in product((11,13),(5,7),(1,2,3),(2,3,4,8,9),range(-15,16)):
    if not J or gcd(p*s*dk,c)>1 or gcd(J,c)>1 or J%dk:
        continue
    Q=s*p*abs(J)
    C=Q//p
    old=Q//(s*p*dk)
    assert old==abs(J)//dk and C//(s*dk)==old
    if C%(s*p*dk)==0:
        assert old==p*(C//(s*p*dk))
    phase+=1

def mat(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))
def det(A):
    return A[0][0]*A[1][1]-A[1][0]*A[0][1]
def inv(A):
    d=det(A)
    return ((F(A[1][1],d),-F(A[0][1],d)),(-F(A[1][0],d),F(A[0][0],d)))
def scale(a,M):
    return tuple(tuple(a*x for x in r) for r in M)
def gam(M,q):
    return det(M)==1 and all(F(x).denominator==1 for r in M for x in r) and M[1][0]%q==0
def W(q,R):
    b=q//R
    a=pow(R,-1,b)
    c=(1-R*a)//b
    return ((R,-c),(q,R*a))

matrices=0
for P,r,c0,b in product((5,7,11),(17,19,23),(2,3,4,8,9),(13,29,35)):
    R0=r*c0*c0
    N=R0*b
    if gcd(P,N)>1 or gcd(R0,b)>1:
        continue
    q=P*N
    wp=W(q,P); wr=W(q,R0); wr0=W(N,R0); wz=W(q,P*R0); a=((P,0),(0,1))
    T=mat(wp,inv(a))
    T2=scale(F(1,P),mat(wp,wp))
    U=mat(wz,inv(mat(wp,wr)))
    T0=mat(wr,inv(wr0))
    T1=mat(mat(mat(a,wr),inv(a)),inv(wr0))
    assert gam(T,N) and gam(T2,q) and gam(U,q) and gam(T0,N) and gam(T1,N)
    assert all(gcd(M[1][1],c0)==1 for M in (T,T2,U,T0,T1))
    # P_a conjugation and exact χ values: all phases are known unit
    # arguments of χ without needing χ(P)=1, regardless of sign.
    assert (T[1][1]-wp[1][1])%c0==0
    matrices+=1

# Exact complex inverse Gram row in rational pairs, conjugate-first.
def cp(x):
    return x[0],-x[1]
def cm(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def ca(x,y):
    return x[0]+y[0],x[1]+y[1]
def cs(a,x):
    return a*x[0],a*x[1]
grams=0
for w,a,b,x,y,z in product((2,3,4,5),(-2,0,1),(-1,0,2),
                            ((2,1),(1,-1)),((0,1),(1,0)),((1,1),(2,-1))):
    P=w*w
    m=(F(w*a,P+1),F(w*b,P+1))
    d=(P+1)*(1-cm(m,cp(m))[0])
    if d<=0:
        continue
    row=(cs(-F(1,d),cp(m)),(F(1,d),F(0)))
    old=cm(z,ca(cm(row[0],cp(x)),cm(row[1],cs(w,cp(y)))))
    closed=cs(F(1,d),cm(z,ca(cs(w,cp(y)),cs(-1,cm(cp(m),cp(x))))))
    assert old==closed
    grams+=1

R=[]
# i, zeta, omega, level rise, occupancy shift, old arch branch
for i,zt,om,lev,sh,typ in (
    (1,0,1,0,0,0),
    (2,1,1,0,0,0),
    (2,0,1,0,1,0),
    (2,0,2,0,0,0),
    (2,0,2,1,0,0),
    (1,0,1,0,0,0),
    (1,0,1,1,0,1),
    (1,0,1,1,0,2),
):
    mx=-10**9
    for a,b,c,pi,eta,s in product(*[(v-5,v+5) for v in
                                     (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-pi-eta+s
        for g in (f-1000,f):
            U=443100
            cross=g+5*s-12000-U
            assert 0<cross<g+2*s
            for v in ((0,g+2*s,cross) if typ==2 else (0,g+2*s)):
                beta=v-g-2*s
                T=min(U,g+5*s-12000-v) if typ==2 else U
                end=T-i*s
                assert end>=sh*s
                for x,z,ch in product((sh*s,(1+sh)*s,end),(0,g),(0,2000)):
                    if not sh*s<=x<=end: continue
                    C=min(x-sh*s,s+max(0,x-(sh+2)*s))
                    u=T-x
                    E=12000 if typ==1 else max(0,1000000-ch-beta-x-(5-i+zt)*s-z)
                    K=(128*z+64*(5*s-1000000+ch+beta+C-om*s)
                         +32*max(0,2*v+2*x-2*(4-lev)*s-3*z)
                         +32*max(0,1000000-ch+u+(i-zt-8)*s-z)+14*E)
                    mx=max(mx,K)
    R.append(mx)
assert R==[-2354148,-2354148,-5009508,-5011938,-5011938,-2354148,-1591616,-809196]
assert [x+381952 for x in R]==[-1972196,-1972196,-4627556,-4629986,
                               -4629986,-1972196,-1209664,-427244]
assert phase and matrices and grams
print(phase,matrices,grams,R)
