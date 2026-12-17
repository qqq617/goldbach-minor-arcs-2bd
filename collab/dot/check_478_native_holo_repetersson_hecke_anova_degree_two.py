"""Exact integer carriers, projective transport and corner check for degree <= 2."""
from math import gcd
from itertools import product
from random import Random

def mat(A,B):
    return [[sum(A[i][k]*B[k][j] for k in (0,1)) for j in (0,1)] for i in (0,1)]

def mv(A,v):
    return [sum(A[i][k]*v[k] for k in (0,1)) for i in (0,1)]

def det(A): return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def wedge(u,v): return u[0]*v[1]-u[1]*v[0]
def inv1(A):
    assert det(A)==1
    return [[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]]

def egcd(x,y):
    if y==0: return (abs(x),1 if x>=0 else -1,0)
    g,a,b=egcd(y,x%y)
    return g,b,a-(x//y)*b

def finite():
    r,rp,s,t=5,7,11,13
    primes=(r,rp,s,t)
    L=r*rp*s*t
    E2=(0,1)
    W=[[0,1],[-1,0]]
    rng=Random(478211)
    seen_full=seen_D=seen_nonprim=seen_passive_nonunit=seen=0
    # Artificial matrices also test passive-prime B-unit failure.
    for i in range(100000):
        e=rng.choice((-1,1))
        g=rng.randint(1,4)
        h=rng.choice((-4,-3,-2,-1,1,2,3,4))
        b,a,j,J=(rng.randint(-90,90) for _ in range(4))
        M=[[b,a],[-e*j,J]]
        A=-det(M)
        if A<=0 or gcd(A,L)!=1: continue
        B=e*a+g*b
        mu=e*(J-g*j)
        if B==0: continue
        assert B*j+e*b*mu==-A
        b4=( (h*J-a)%r==0, a%rp==0, (h*mu-B)%s==0, B%t==0 )
        vin=(E2,E2,(e*g,1),(e*g,1))
        vout=((h,1),E2,(h,1),E2)
        V=[[e*g,1],[1,0]]
        N=mat(mat(W,M),V)
        assert N==[[e*mu,-e*j],[-e*B,-b]] and det(N)==A
        div=gcd(B,mu)
        D=div if i%2==1 else 1
        assert A%D==0
        N1=[[N[i][0]//D,N[i][1]] for i in (0,1)]
        assert det(N1)==A//D
        for p,v,u,act in zip(primes,vin,vout,b4):
            vin0=mv([[0,D],[1,-e*g]],v)
            vout0=mv(W,u)
            assert vin0[0]%p and vout0[0]%p
            assert (wedge(mv(N1,vin0),vout0)%p==0)==act
        if all(b4):
            assert gcd(B,rp*s)==1
            seen_full+=1
        if not all(b4) and gcd(B,rp*s)>1: seen_passive_nonunit+=1
        seen_D+=D>1
        seen_nonprim+=gcd(gcd(N1[0][0],N1[0][1]),gcd(N1[1][0],N1[1][1]))>1
        seen+=1
    print("matrix",seen,seen_full,seen_D,seen_nonprim,seen_passive_nonunit)
    assert min(seen_full,seen_D,seen_nonprim,seen_passive_nonunit)>0

    # Exact Hermite step for every nonprimitive or primitive det n in Γ0 level C.
    seen=nonprimitive=0
    for a,b,c,d in product(range(-12,13),repeat=4):
        C=6
        n=a*d-b*c
        if c%C or n<=0 or gcd(n,C)!=1: continue
        g=gcd(a,c)
        assert gcd(g,C)==1
        aa,cc=a//g,c//g
        gg,v,u_neg=egcd(aa,cc)
        assert gg==1
        G=[[aa,-u_neg],[cc,v]]
        assert det(G)==1 and G[1][0]%C==0
        H=mat(inv1(G),[[a,b],[c,d]])
        assert H[0][0]==g and H[1][0]==0 and H[1][1]==n//g
        assert mat(G,H)==[[a,b],[c,d]]
        seen+=1
        nonprimitive+=gcd(gcd(a,b),gcd(c,d))>1
    print("Hermite",seen,nonprimitive)
    assert nonprimitive>0

def corners():
    centers=(146161,147033,147325,499179,60769,147650)
    mx=[-10**20]*4
    for d in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=[x+y for x,y in zip(centers,d)]
        nu=a+b+c
        q=pi+eta
        f=nu-q+s
        h=nu+q+s-1_000_000
        r0=2*s-h
        assert f+h==2*nu+2*s-1_000_000
        for j in range(4):
            E=(-64_000_000+14_000_000+128*j*s+128*64*100
               +64*max(0,r0+3200-j*s)+64*max(0,f-j*s))
            mx[j]=max(mx[j],E)
    print("exponents / 128e6",mx)
    assert mx==[-37748224,-30104448,-11381120,7518720]

corners()
finite()
