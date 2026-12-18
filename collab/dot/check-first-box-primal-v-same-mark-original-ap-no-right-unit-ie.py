from itertools import product
from math import gcd

def inv(a,p):
    return pow(a,-1,p) if p>1 else 0

ph=badV=rs=ps=0
for u,v,g,A in product((2,3,5,7,9,11,15,25,35,55,75,99),
                       range(171,215),(1,2,3),(16,17,19,23,31)):
    p,p1,r,r1=3,5,7,11
    P,R,q=p*p1,r*r1,p*p1*r*r1
    a=2
    w=v-a*u*g
    if w<=0 or gcd(v,u*R)!=1 or gcd(w,P)!=1 or gcd(A,q)!=1:
        continue
    sh=(p if u%p==0 else 1)*(p1 if u%p1==0 else 1)
    m=P//sh
    c=u*R*sh
    N=u*q
    y0=A*inv(v,u)%u
    z=(v*y0-A)//u
    z1=(w*y0-A)//u
    for h1,h2 in ((1,2),(-1,2),(2,-1),(-2,-1)):
        n=h1*p1*r1-h2*p*r
        lhs=u*P*n*z*inv(v*P,R)+u*R*n*z1*inv(w*R,P)-n*y0
        rhs=-m*A*n*inv(m*v,c)-c*A*n*inv(c*w,m)-(N//sh)*A*n*a*g*inv(R*m*v*w,sh)
        assert (lhs-rhs)%N==0
        ph+=1
        badV+=gcd(v,m)>1
        rs+=gcd(u,R)>1
        ps+=sh>1

# At q=p^e, reduction modulo Phi_q(X)=sum(X**(j*q/p),j=0..p-1)
# is exact: coefficients of X^(r+j*q/p) differ by the same amount for every j.
def eq_poly(L,R,p):
    q=len(L)
    assert len(R)==q and q%p==0
    step=q//p
    return all(len({L[r+j*step]-R[r+j*step] for j in range(p)})==1
               for r in range(step))

shared=free=failed=zero=0
for p in (3,5,7):
    a,A,R,P0=2,1,2,2
    for aa in (1,2,3):
        q=p**(aa+1)
        c=2
        for k,ell in product((0,1,2,3,7),range(5)):
            L=[0]*q
            ref=[0]*q
            sel=(a*k+ell*R)%p==0
            for v in range(1,q):
                if v%p==0:
                    continue
                h=inv(c,q)*(k*v-A*inv(v,q))%q
                for g in range(p):
                    exponent=h+(q//p)*inv(P0,p)*g*(ell-A*a*inv(R*v*v,p))
                    L[exponent%q]+=1
                if sel:
                    ref[h]+=p
            assert eq_poly(L,ref,p)
            if k%p==0:
                assert eq_poly(ref,[0]*q,p)
                zero+=1
            shared+=1
            failed+=not sel
    u=2
    c=u*R*P0
    for k,ell in product((0,1,2,3,7),range(5)):
        L=[0]*p
        ref=[0]*p
        sel=(a*k+ell*R)%p==0
        for v,g in product(range(p),repeat=2):
            w=(v-a*u*g)%p
            if w==0:
                continue
            ex=inv(c,p)*(k*v-A*inv(w,p))+ell*inv(P0,p)*g
            L[ex%p]+=1
        if sel:
            for w in range(1,p):
                ref[(inv(c,p)*(k*w-A*inv(w,p)))%p]+=p
        assert eq_poly(L,ref,p)
        free+=1
print(ph,"phases;",badV,"v nonunit at free p;",rs,"r-shared;",ps,"p-shared")
print(shared,"shared local checks;",free,"free local checks;",failed,"false selectors;",zero,"marked zeros")
