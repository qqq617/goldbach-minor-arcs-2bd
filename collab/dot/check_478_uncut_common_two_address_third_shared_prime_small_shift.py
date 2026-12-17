from itertools import product
from math import gcd

def inv(a,n):
    return pow(a,-1,n) if n>1 else 0

def units(n):
    return [x for x in range(n) if gcd(x,n)==1]

def mul(X,Y):
    a,b,c,d=X; e,f,g,h=Y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def det(X):
    a,b,c,d=X
    return a*d-b*c

def matinv(X):
    a,b,c,d=X
    assert det(X)==1
    return d,-b,-c,a

def U(t):
    return 1,t,0,1

def tau(aclass,W,R,w):
    assert gcd(W,R)==1 and W%w==0
    a=next(aclass+w*j for j in range(W) if gcd(aclass+w*j,W)==1)
    d=inv(a*R,W)
    b=(a*R*d-1)//W
    T=(a,b,W,R*d)
    assert det(T)==1 and d%w==inv(a*R,w)
    return T

geo=shift=hecke=badcount=0
for cR,u,r,C_E,D,base,i in ((8,2,8,5,7,11,3),
                             (8,4,8,9,7,13,5),
                             (16,2,16,5,7,19,3),
                             (27,3,27,5,7,11,2),
                             (27,3,9,4,7,13,5),
                             (36,6,36,5,7,11,13),
                             (72,6,72,5,7,11,13),
                             (25,5,25,4,7,11,3)):
    w=r//gcd(r,u)
    R=D*C_E*C_E
    dki=base*i
    W=13*17*cR*u*dki
    if gcd(W,R)>1:
        # keep right-prime labels prime to the designated opposite factor
        W=17*19*cR*u*dki
    assert gcd(W,R)==1 and W%w==0 and gcd(dki,w)==1
    N=R*W*w
    assert N//gcd(W*W,N)==R and gcd(W,N//W)==w
    reps={a:tau(a,W,R,w) for a in units(w)}
    for al,T in reps.items():
        a,b,_,Rd=T
        d=Rd//R
        for l in (2,3,5,7,11,13,17,19,23):
            if gcd(l,N)>1:
                continue
            seen=[]
            for H in [(1,b0,0,l) for b0 in range(l)]+[(l,0,0,1)]:
                M=mul(H,T)
                g=gcd(M[0],M[2])
                A,C=M[0]//g,M[2]//g
                j=C//W
                assert g in (1,l) and C%W==0 and gcd(C,R*w)==w
                a2=(A*j)%w
                assert a2==(al*l if g==1 else al*inv(l,w))%w
                T2=reps[a2]
                a2i,_,_,Rd2=T2
                DX=inv(A,C)
                X=(A,(A*DX-1)//C,C,DX)
                assert det(X)==1
                J=j*Rd2-DX
                assert J%w==0
                t=J//w*inv(C//w,R)%R
                G=mul(mul(X,U(t)),matinv(T2))
                assert det(G)==1 and G[2]%N==0
                V=mul(matinv(mul(G,T2)),M)
                assert V[0]==g and V[2]==0 and V[3]==l//g and V[1]%R==0
                # Full conductor residues producing the two character weights.
                assert H[0]*G[3]%r==a2i*g*inv(a,r)%r
                assert H[0]*G[3]%C_E==(l//g)%C_E
                if g==1:
                    seen.append(V[1]//R%l)
                else:
                    badcount+=1
                hecke+=1
            assert sorted(seen)==list(range(l))
        for j in (-11,-2,-1,1,2,11):
            if gcd(j,R*w)>1:
                continue
            C=W*abs(j)
            raw=C//W
            J2=dki*j
            for h in range(-5,16):
                y=d*raw+w*h
                if gcd(y,C)>1:
                    continue
                c=R*(C*d-W*y); drep=-C*b+R*a*y
                assert c%N==0 and gcd(c,drep)==1
                assert drep%r==(R*a*y)%r and drep%C_E==raw%C_E
                aa=inv(drep,abs(c)) if c else (1 if drep==1 else -1)
                bb=(aa*drep-1)//c if c else 0
                X=mul((aa,bb,c,drep),T)
                assert X[2:]==(C,R*y) and X[0]%C==inv(R*y,C)
                geo+=1
                for k0 in (-13,-1,1,13):
                    if gcd(k0,C_E*r)>1:
                        continue
                    f=u*J2*inv(C_E*k0,r)%r
                    aconst=u*(1 if J2>0 else -1)*dki*inv(d*C_E*k0,w)%r
                    assert f*inv(y,r)%r==aconst
                    assert inv(y*(y-f),r)==inv(y*y,r)*inv(1-aconst,r)%r
                    shift+=1

nums=[]
for Z,V,T,H in ((0,213700,443100,-1),(0,284400,443100,6000),
                (0,0,332800,-1),(0,0,404500,6000),
                (20000,223500,443100,-1),(20000,294200,443100,6000),
                (20000,0,342800,-1),(20000,0,414300,6000)):
    mx=-10**9
    for a,b,c,p,e,s in product(*[(X-5,X+5) for X in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-e+s
        h=s if H<0 else H
        for g in (f-1000,f):
            assert g>=Z and 0<h<2*s<T
            for zR,zE in ((Z,0),(Z,g-Z),(g,0)):
                z=zR+zE
                for v,zu,t,ch in product((0,V or g+2*s),(0,zR),(0,h,T),(0,2000)):
                    u=T-t; beta=v-g-2*s
                    ct=min(t,h+max(0,t-2*s))
                    bound=(381952+64*zE+32*zu+64*(5*s-1000000+ch+beta+ct)
                         +32*max(0,2*(v+t-4*s)-3*zE-2*zR-zu)
                         +32*max(0,1000000-ch+u-8*s-z)
                         +14*max(0,1000000-ch-beta-t-5*s-z))
                    mx=max(mx,bound)
    assert 256*200*7//8==44800
    nums.append(mx+44800)
assert nums==[-13632,-29312,-138944,-27264,-39232,-54912,-138944,-52864]
assert min(-x for x in nums)==13632
assert (geo,shift,hecke,badcount)==(1294,5176,1104,53)
print(geo,shift,hecke,badcount,nums)