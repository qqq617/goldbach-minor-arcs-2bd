#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

def strip(P):
    P=list(P)
    while P and P[-1]==0: P.pop()
    return tuple(P)

def mul(P,Q0):
    if not P or not Q0: return ()
    R=[0]*(len(P)+len(Q0)-1)
    for i,a in enumerate(P):
        for j,b in enumerate(Q0): R[i+j]+=a*b
    return strip(R)

def primitive(P):
    P=strip(P)
    if not P: return ()
    d=lcm(*(Q(x).denominator for x in P))
    z=[int(d*x) for x in P]
    m=gcd(*z)
    return tuple(x//(m if z[-1]>0 else -m) for x in z)

def divide(P,Q0):
    P=list(map(Q,P)); Q0=list(map(Q,Q0))
    R=[Q(0)]*max(len(P)-len(Q0)+1,0)
    while len(P)>=len(Q0):
        i=len(P)-len(Q0)
        a=P[-1]/Q0[-1]
        R[i]=a
        for j,b in enumerate(Q0): P[i+j]-=a*b
        P=list(strip(P))
    return strip(R),tuple(P)

def poly_gcd(P,Q0):
    while Q0:
        P,Q0=Q0,divide(P,Q0)[1]
    return primitive(P)

def determinant(A):
    n=len(A)
    A=[list(map(Q,row)) for row in A]
    ans=Q(1)
    for j in range(n):
        i=next((i for i in range(j,n) if A[i][j]),None)
        if i is None:return 0
        if i!=j:A[i],A[j]=A[j],A[i];ans=-ans
        a=A[j][j];ans*=a
        for i in range(j+1,n):
            b=A[i][j]/a
            for k in range(j,n):A[i][k]-=b*A[j][k]
    assert ans.denominator==1
    return int(ans)

def resultant(P,Q0):
    m,n=len(P)-1,len(Q0)-1
    a,b=P[::-1],Q0[::-1]
    M=[[0]*i+list(a)+[0]*(n-1-i) for i in range(n)]
    M += [[0]*i+list(b)+[0]*(m-1-i) for i in range(m)]
    return determinant(M)

def ev(P,x):
    y=0
    for a in reversed(P): y=y*x+a
    return y

def pol(args):
    k=len(args)//2
    c=Counter(args[:k]);c.subtract(args[k:])
    d={g:a for g,a in c.items() if a}
    P=[0]*len(d)
    for g,a in d.items():
        R=(1,)
        for h in d:
            if g!=h:R=mul(R,(-h,1))
        for i,b in enumerate(R):P[i]+=a*b
    return strip(P),tuple(d)

poly=set()
nr=0
for gs in product(range(1,5),repeat=4):
    P,J=pol(gs)
    if P:poly.add(P)
    active_den=(1,)
    for g in J:active_den=mul(active_den,(-g,1))
    for r in (11,13,17):
        if J:assert all(ev(P,g)%r for g in J)
        for w in range(r):
            if w in gs:continue
            a,b,c,d=gs
            lhs=(pow(w-a,-1,r)+pow(w-b,-1,r)-pow(w-c,-1,r)-pow(w-d,-1,r))%r
            assert lhs==ev(P,w)*pow(ev(active_den,w),-1,r)%r
            nr+=1

nc=0
for P,Q0 in product(sorted(poly),repeat=2):
    G=poly_gcd(P,Q0)
    PU,rem=divide(P,G);assert not rem
    QU,rem=divide(Q0,G);assert not rem
    U,V=primitive(PU),primitive(QU)
    R=resultant(U,V)
    assert R
    mark=R*gcd(*P)*gcd(*Q0)
    for r in (11,13,17):
        for w in range(r):
            if ev(P,w)%r==ev(Q0,w)%r==0:
                assert ev(G,w)%r==0 or mark%r==0
                nc+=1

def factors(n):
    n=abs(n); out={}
    for p in range(2,n+1):
        while n%p==0:out[p]=out.get(p,0)+1;n//=p
        if n==1:break
    return out

ni=0
for w,k in product((Q(0),Q(5),Q(3,2),Q(31,7)),(2,3)):
    C={}
    for gs in product(range(1,9),repeat=k):
        if w in gs:continue
        y=sum((1/(w-g) for g in gs),Q(0))
        C.setdefault(y,[]).append(gs)
    for v in C.values():
        for s,t in product(v,repeat=2):
            ds=[w.numerator-w.denominator*g for g in s+t]
            fs=[factors(n) for n in ds]
            ideal={}
            for p in set().union(*fs):
                m=max(f.get(p,0) for f in fs)
                for a in range(1,m+1):
                    J=tuple(i for i,f in enumerate(fs) if f.get(p,0)>=a)
                    assert len(J)>=2
                    ideal[J]=ideal.get(J,1)*p
            for i,n in enumerate(ds):
                q=1
                for J,z in ideal.items():
                    if i in J:q*=z
                assert q==abs(n)
            ni+=1

nf=0
for r,u in product((11,17),(8,9,14,15,16)):
    if gcd(r,u)!=1:continue
    primes=(19,23,29,31,37,41,43,47)
    packet={}
    for p,a in product(primes,(-3,-2,-1,1,2,3)):
        assert gcd(p,u*r)==1
        packet.setdefault(a*pow(p,-1,r)%r,[]).append((p,a))
    pairs=[]
    for J in packet.values():
        for (p,a),(pp,ap) in product(J,repeat=2):
            z=a*pp-ap*p
            assert z%r==0
            k=z//r
            if k==0:assert (p,a)==(pp,ap)
            pairs.append((p,a,pp,ap,k))
    A=70
    for (p,a,pp,ap,k),(q,b,qq,bq,kp) in product(pairs,repeat=2):
        M=k*q*qq-kp*p*pp
        x=(a*pow(p,-1,u)-ap*pow(pp,-1,u)-b*pow(q,-1,u)+bq*pow(qq,-1,u))%u
        assert (A*x)%u==0 if (A*M)%u==0 else (A*x)%u!=0
        if M==0 and k:
            assert {p,pp}=={q,qq} and k==kp
        nf+=1

boxes=tuple(product((Q('.28995'),Q('.29005')),
                    (Q('.29989'),Q('.300185')),
                    (Q('.5624'),Q('.5625'))))
f=lambda z,s,q:z+s-q
h=lambda z,s,q:z+s+q-1
assert max(10*f(z,s,q)-z for z,s,q in boxes)==Q('-.011700')
assert max(20*f(z,s,q)-z-s for z,s,q in boxes)==Q('-.033535')
assert min(2*h(z,s,q)-z for z,s,q in boxes)>0
base=lambda z,s,q:h(z,s,q)-f(z,s,q)/2+max(0,2*h(z,s,q)-z)/2
assert max(base(z,s,q)-18*Q('.0085') for z,s,q in boxes)==Q('-.0064225')
assert min(11*f(z,s,q)-max(z,s) for z,s,q in boxes)>0
assert max(base(z,s,q)+(22*f(z,s,q)-z-s)/2-20*Q('.008')
           for z,s,q in boxes)==Q('-.002605')
print(nr,'active-numerator evaluations;',nc,'common/good/bad finite roots;',
      ni,'valuation-pattern reconstructions;',nf,'original packet orthogonality tests;',
      len(boxes),'exact corners')
