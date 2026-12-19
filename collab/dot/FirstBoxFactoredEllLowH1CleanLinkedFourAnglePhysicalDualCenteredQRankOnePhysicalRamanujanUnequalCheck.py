#!/usr/bin/env python3
"""Exact checks: physical-u shared unit phases, Jacobian and width census."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

def e(x): return x%1

def crt(a,m,b,n):
    return (a+m*((b-a)*pow(m,-1,n)%n))%(m*n)

phase_count=adj_count=rev_count=role_count=width_count=0
for p,U,V,d in ((5,7,11,12),(7,5,11,6),(11,7,5,6)):
    P=U*V;N=p*P;Q=p*U;Qp=p*V
    assert F(1,p*p*P)*F(N*N,P)==1
    for z,zp in ((-1,2),(2,-1),(0,1),(1,0)):
        Z=crt(z,U,zp,V)
        for a,b,c,j in ((1,0,0,1),(0,1,-1,0),(1,1,0,1)):
            X1,R1=a,-a*Z+b*P
            X2,R2=c,-c*Z+j*P
            assert X1*R2-X2*R1==P
            class1=[-(R+zp*X)*pow(z-zp,-1,p)%p for X,R in ((X1,R1),(X2,R2))]
            class2=[(X-la)%p for X,la in zip((X1,X2),class1)]
            assert (class1[0]*class2[1]-class1[1]*class2[0])%p!=0
            for tag in range(Qp):
                t1,t2=[crt(X*tag*pow(U,-1,V),V,lap*tag*pow(U,-1,p),p)
                       for X,lap in zip((X1,X2),class2)]
                assert (R2*t1-R1*t2)%V==0
                assert (X1*t2-X2*t1)%V==0
                chy=-(R2*t1-R1*t2)//V
                cuy=-(X1*t2-X2*t1)//V
                adj_count+=1
                for A0 in (-1,0,1):
                    Cy=(F(chy)-F(N*A0*pow(N,-1,d),d),F(cuy))
                    for h,u,hp,up,s1 in product(range(-1,2),range(-1,2),range(-1,2),range(-1,2),(0,1,-1)):
                        wy=(zp*u+Qp*h,u);wk=(z*up+Q*hp,up)
                        w=(wy[0]+wk[0],u+up)
                        y1,y2=(X1*wy[0]+R1*wy[1], X2*wy[0]+R2*wy[1])
                        assert y1%V==y2%V==0
                        y1//=V;y2//=V
                        Psis=[crt(X*w[0]+R*w[1],U,la*(w[0]-z*w[1]),p)
                              for X,R,la in zip((X1,X2),(R1,R2),class1)]
                        assert (V*y1-Psis[0])%Q==(V*y2-Psis[1])%Q==0
                        m1,m2=((ps*pow(V,-1,Q)-Q*0-y)//Q
                               for ps,y in zip(Psis,(y1,y2)))
                        A1=m1-F(A0*X1*pow(N,-1,d),d)-F(t1,Qp)-F(Psis[0]*pow(V,-1,Q),Q)
                        A2=m2-F(A0*X2*pow(N,-1,d),d)-F(t2,Qp)-F(Psis[1]*pow(V,-1,Q),Q)
                        assert (p*(R2*A1-R1*A2),p*(X1*A2-X2*A1))==(Cy[0]-wy[0],Cy[1]-wy[1])
                        W1=wk[1]+Cy[1];W2=wy[1]-Cy[1]
                        assert W1.denominator==W2.denominator==1
                        g1=F(1,6)+F((u+s1)%p,p)
                        g2=F(5,6)+F((up-tag)%p,p)
                        assert e((g1+g2)*(-W2)+g1*w[1])==e(g1*W1-g2*W2)
                        assert (W1%p==0 and W2%p==0)==(W1%p==0 and w[1]%p==0)
                        phase_count+=1

for left,right in product(range(4),repeat=2):
    U1=[(0,i) for i in range(4) if i!=left]
    U2=[(1,i) for i in range(4) if i!=right]
    for k in range(3):
        for deleting in combinations(U1+U2,k):
            V1=[i for j,i in U1 if (j,i) not in deleting and i]
            V2=[i for j,i in U2 if (j,i) not in deleting and i]
            if len(V1)<=1 and len(V2)<=1:
                assert left and right and k==2
                assert sorted(j for j,i in deleting)==[0,1] and all(i for j,i in deleting)
            role_count+=1
    rev_count+=1

for xs in product(range(5),repeat=3):
    for i,j in product(range(3),repeat=2):
        d=max(xs)+xs[i]+xs[j]
        assert d-2*sum(xs)<=max(xs)
        width_count+=1

front=F('.0873425')
both=F('.3400')+F('.8900')-F('1.311965')-F('.299890')
one=F('.1700')+F('.8900')+F('.1720')+F('.0075')-F('1.311965')-F('.299890')
unsafe=F('.3420')+7*F('.300185')-2*F('1.311965')-3*F('.147155')+F('.0720')
assert front+both/4==F('-.00812125') and front+one/4==F('-.00574625')
assert unsafe==F('-.550100')
print(phase_count,adj_count,rev_count,role_count,width_count, float(both),float(one),float(unsafe))
