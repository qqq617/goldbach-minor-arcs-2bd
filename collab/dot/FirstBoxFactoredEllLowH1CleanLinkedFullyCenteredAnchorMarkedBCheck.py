from fractions import Fraction as F
from itertools import product
from math import gcd

C={"anchor_flag":0,"residue":0,"carrier":0,"reciprocity":0,
   "nu_carrier":0}
def inv(a,m):
    return pow(a,-1,abs(m)) if abs(m)>1 else 0
def fr(v):
    return v%1

for d,q,bq,p,nu,k,j in product((8,9,11,25,27,32,77),(89,97),
       (-17,-5,-2,-1,1,3,7,19),(101,103,107),
       (-5,-1,1,4,7),(-3,-1,1,6),(-12,-1,0,1,11)):
    if not 0<abs(nu)<d or gcd(3*q*bq*p,d)!=1:
        continue
    v0=(3*nu*inv(q,d))%d
    v=v0+d*j
    B=q*bq
    assert v%d and v0 and (q*v-3*nu)%d==0
    C["residue"]+=1
    assert B%q==0
    C["anchor_flag"]+=1
    for delta in (-3,-1,0,1,7):
        D=v-d*bq*delta
        assert D
        assert ((q*v-d*B*delta)%p==0)==(D%p==0)
        C["carrier"]+=1
    lhs=F(k*(j+v0*inv(d,p))*inv(bq,p),p)
    rhs=-F(k*j*inv(p,bq),bq)-F(k*v0*inv(p,d*bq),d*bq)+F(k*(d*j+v0),d*bq*p)
    assert fr(lhs-rhs)==0
    C["reciprocity"]+=1

for p,pp,k,kp,bq,q,y in product((101,103),(101,103),(-6,-2,-1,1,2,7),(-7,-4,1,3,4),
                                  (-23,-13,-1,1,3,17),(89,97),(-7,-1,0,1,17)):
    U=k*pp-kp*p
    if U%bq or p==pp: continue
    D=U//bq
    assert gcd(D,p*pp)==1
    Y=5*q*p*pp*y+3*D
    assert Y and Y%p and Y%pp
    C["nu_carrier"]+=1

f=lambda *a:tuple(map(F,a))
R=[]
for S,N,PS,B,b,g,H in product(f(".29989",".300185"),f(".28995",".29005"),
        f(".5624",".5625"),f(".2899",".2903"),f("0",".0054"),f("0",".00275"),
        f("0",".0085")):
    for G,K in product((0,g),(S/2,N+PS+S-1)):
        FF=N+S-PS
        J=FF-G
        U=b+2*S-B
        X=K+U-H
        E=H+3*S-U
        L=S-K
        R4=S-b-2*g-B+(L-H)/2
        diag=(E-X-2*L-K)
        off=(2*K-X-J)
        arc1=E-3*S-L
        arc2=E-X-S-L
        R.append((R4+diag/2,R4+off/2,R4+arc1/2,R4+arc2/2))
assert tuple(max(c) for c in zip(*R))==f("-.0707225","-.0086750","-.1449500","-.0707225")
print(C)
print(len(R), tuple(max(c) for c in zip(*R)))
