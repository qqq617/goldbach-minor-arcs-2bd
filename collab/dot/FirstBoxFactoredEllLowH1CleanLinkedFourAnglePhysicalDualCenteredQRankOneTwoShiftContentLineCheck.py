from fractions import Fraction as F
from itertools import product
from math import gcd

def det(a,b): return a[0]*b[1]-a[1]*b[0]
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(c,a): return tuple(c*x for x in a)
def sub(a,b): return add(a,scale(-1,b))
def dist(x):
    t=x%1
    return min(t,1-t)

trans=contents=lag=clock=zero=0
for p,q,Q,zp,z in ((3,7,13,2,-1),(5,11,17,-2,3),(7,13,19,1,2)):
    Qp=p*q
    N=Q*Qp
    d=8
    Ni=pow(N,-1,d)
    for j in (-4,-3,-2,-1,1,2,3,4):
        if gcd(j,p)>1: continue
        beta=(zp*p+j*Qp,p)
        b=pow(j,-1,p)
        a=(j*b-1)//p
        gam=(a*Qp+zp*b,b)
        assert det(beta,gam)==Qp
        for tag in range(p):
            ds=tag*(Qp//p)
            u=(-Q*pow(Q,-1,Qp)*ds,0)
            assert u[0]%Q==0 and det(beta,u)%Qp==0
            x=F(det(u,gam),Qp)
            n=det(beta,u)//Qp
            assert add(scale(x,beta),scale(n,gam))==u
            v=x-F(x+F(1,2)).__floor__()
            uL=sub(u,scale(v,beta))
            assert all(t.denominator==1 for t in uL)
            assert (uL[0]-zp*uL[1])%Qp==0 and abs(v)<=F(1,2)
            contents+=1
            for h,k,k1,k2,A0 in product(range(-3,4),range(-2,3),
                                         range(-1,2),range(-1,2),(-1,1,3)):
                w0=add(scale(h,beta),scale(k,gam))
                wk0=(k1*Q+z*k2,k2)
                C0=(-F(A0*Ni*N,d),0)
                C1=add(C0,u)
                w=add(w0,uL)
                wk=sub(wk0,u)
                assert sub(w,C1)==sub(sub(w0,scale(v,beta)),C0)
                assert add(w,wk)==sub(add(w0,wk0),scale(v,beta))
                assert (wk[0]-z*wk[1])%Q==0
                trans+=1
                lag+=1
    for A0,s1,s2,y,x in product((-3,-1,1,3),(-17,0,5,42),(-23,0,7,37),
                                  (1,2,3,p),(1,2,3,q)):
        yc=-F(A0*Ni*N,d)-Q*pow(Q,-1,Qp)*s2
        kc=-yc+s1
        assert dist(F(yc*y,Qp))==dist(F(A0*pow(Qp,-1,d)*y,d)+F(s2*y,Qp))
        assert dist(F(kc*x,Q))==dist(F(A0*pow(Q,-1,d)*x,d)+F(s1*x,Q))
        clock+=2
    for m,n,a,b in product(range(-5,6),range(-5,6),(1,2,3),(1,2,3)):
        if abs(m*b)>=Q or abs(n*a)>=Qp: continue
        if Qp*m*b-Q*n*a==0:
            assert m==n==0
            zero+=1
assert F(".290050")+2*F(".599280")-F(".450925")==F("1.037685")<4*F(".299890")
print(dict(content_decompositions=contents,joint_frequency_reparametrizations=trans,
       literal_lag_reparametrizations=lag,two_clock_centers=clock,zero_carriers=zero))
