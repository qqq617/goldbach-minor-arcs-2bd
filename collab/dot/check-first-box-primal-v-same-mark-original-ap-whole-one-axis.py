from fractions import Fraction as F
from itertools import product
from math import gcd

counts={k:0 for k in ("p","r","zero","negative","nonunit")}
for role,tag in product(("p","r"),((3,5,7,11),(7,11,3,5))):
    b,P,PP,RR=tag
    R0=P*RR if role=="p" else RR
    M=PP if role=="p" else P*PP
    q1,q2=b*P,PP*RR
    Q=q1*q2
    for u,nu,j,A in product((4,8,13,16,17),range(-29,30),(0,1,-1,2,-2),(16,19,-23)):
        a=2;C=u*R0;c=C*M;wp=nu+a*j*u
        if not nu or gcd(u,Q)>1 or gcd(nu,C)>1 or gcd(wp,M)>1 or gcd(A,Q)>1:
            continue
        x=(nu+C*(a*j*pow(R0,-1,M)%M))%c
        assert gcd(x,c)==1
        for h1,h2 in product((1,-1,2),repeat=2):
            n=h1*q2-h2*q1
            den=b*M*nu*C
            lhs=-A*n*pow(b*x,-1,c)*(den//c)
            if role=="p":
                d1=b*nu;d2=M*nu
                c1=A*pow(u*P,-1,abs(d1))
                c2=A*pow(RR,-1,abs(d2))*(-pow(u,-1,abs(d2))+nu*pow(u*wp,-1,M))
                assert (c1*P*u-A)%(abs(d1))==0
                assert (c2*RR*u+A)%abs(nu)==0
                assert (c2*RR*wp+A*a*j)%abs(d2)==0
            else:
                d1=b*P*nu;d2=PP*nu
                c1=A*(pow(u,-1,abs(d1))-b*nu*pow(b*u*wp,-1,P))
                c2=A*pow(RR,-1,abs(d2))*(-pow(u,-1,abs(d2))+nu*pow(u*wp,-1,PP))
                assert (c1*u-A)%abs(b*nu)==0
                assert (c1*wp-A*a*j)%abs(P*nu)==0
                assert (c2*RR*u+A)%abs(nu)==0
                assert (c2*RR*wp+A*a*j)%abs(d2)==0
            rhs=(den//d1)*c1*h1+(den//d2)*c2*h2-A*h1*q2+A*h2*q1
            assert (lhs-rhs)%abs(den)==0
            if not j:
                assert c1%(1 if role=="p" else P)==0
                assert c2%(M if role=="p" else PP)==0
                assert (c1*(P if role=="p" else 1)*u-A)%abs(b*nu)==0
            counts[role]+=1
            counts["zero"]+=not j
            counts["negative"]+=nu<0
            counts["nonunit"]+=gcd(nu,b*M)>1
assert counts==dict(p=30456,r=30132,zero=11448,negative=30294,nonunit=33696)
print(counts)

fr=tuple(tuple(map(F,row.split())) for row in (
   ".14995 .15005",".25995 .26005",".199815 .20006",
   ".49995 .50000",".06245 .06250"))
pos=seed=-1
for x,y,d,pi,e in product(*fr):
    N=x+y; B=pi+e-d; h=N+d+pi+e-1; f=N-B
    g=f-F(".018"); K=B+3*d-N
    assert F(".018")+g+K-4*d==-d
    pos=max(pos,-d)
    seed=max(seed,h-d)
assert pos==F("-.199815") and seed==F("-.027400")
print("32 corners; nonzero j:",pos,"zero j and artificial seeds:",seed)
