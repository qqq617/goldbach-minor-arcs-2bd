from fractions import Fraction as F
from itertools import product
from math import gcd

C={"v_alias":0,"d_phase":0,"shared_residue":0,"true_delta":0,"injective":0,
   "prime_survives":0,"translated":0}
for d,B,q,pa,p1,p2 in product((7,8,9,11,25,27),(-13,-5,-1,1,3,7,17),
                              (137,139),(149,151),(157,163),(167,173)):
    P=pa*p1*p2
    M=q*P
    if gcd(abs(d*B),M)!=1 or gcd(d,B)!=1: continue
    inv=lambda x,n: pow(x,-1,abs(n)) if abs(n)>1 else 0
    for ka,k1,k2 in ((-7,-11,3),(2,7,-4),(47,1,5)):
        nn=ka*p1*p2+k1*pa*p2+k2*pa*p1
        U0=(ka*inv(pa,d*B)+k1*inv(p1,d*B)+k2*inv(p2,d*B))%abs(d*B)
        assert (P*U0-nn)%abs(d*B)==0
        for j in (-17,-3,0,1,57):
            rho=B*j+q*U0
            D=(rho*P-q*nn)//B
            assert B*D==rho*P-q*nn
            assert (P*j-D)%d==0
            for nu in (-5,-1,1,3):
                if abs(nu)>=d: continue
                v0=(3*nu*inv(q,d))%d
                X=F(v0*j,d)-F(3*nu*D*inv(M,d),d)
                assert X%1==0
                C["d_phase"]+=1
            m,n=q*pa,p1*p2
            U=rho*pa-q*ka
            V=k1*p2+k2*p1
            assert n*U-m*V==B*D
            assert (U*inv(m,B)-V*inv(n,B))%abs(B)==0
            assert (D*inv(m*n,d)-inv(B,d)*(U*inv(m,d)-V*inv(n,d)))%d==0
            assert gcd(D,pa)==1
            assert F(rho,q)-F(nn,P)==F(B*D,M)
            C["true_delta"]+=1
            C["shared_residue"]+=1
            C["prime_survives"]+=1
            C["v_alias"]+=1

for q,pa in product((137,139),(149,151)):
    U={}
    for r,k in product(range(-25,26),range(-19,20)):
        pts=(r,k)
        f=r*pa-q*k
        assert f not in U or U[f]==pts
        U[f]=pts
        C["injective"]+=1

for s1,s2,err,dt in product((F(1,3),F(-2,5)),(F(-1,2),F(1,5)),
                            (F(-1,50),F(1,100)),(F(-1,20),F(1,15))):
    cr=s1+s2
    rhs=cr+err
    lhs=rhs+dt
    L=41
    assert L*(lhs-cr)-L*(rhs-cr)==L*dt
    C["translated"]+=1
print(C)
