from math import gcd
from fractions import Fraction as F
from itertools import product
from cmath import exp,pi

def e(x):
    return exp(2j*pi*float(x))
def P(k,l):
    return (2+k%3)*(1+l*l%7)

N0=N1=N2=N3=0
for q,s,pb,pc in [(3,5,7,11),(5,7,11,13),(7,11,13,17)]:
    P_=pb*pc
    Q=q*s*P_
    M=q*s
    for c,xi,kp,gam in product([-2,1,2,19],[-19,-1,1,19],range(-7,8),range(-4,5)):
        if c<=0 or gcd(c*xi,Q)!=1:
            continue
        V0=c*((kp*P_*pow(c*xi,-1,M))%M)
        R0=(V0*xi-kp*P_)//M
        assert V0*xi==M*R0+kp*P_
        for z in [-2,0,2]:
            V,R=V0+c*M*z,R0+c*xi*z
            assert V*xi==M*R+P_*kp
            assert (V%q==0)==(kp%q==0)
            assert (V%s==0)==(kp%s==0)
            jo=kp*pow(q,-1,s)%s
            k=(kp-q*jo)//s
            assert (kp%q==0)==(k%q==0)
            N0+=1
        for j in [-5,0,5]:
            r=P_*j-c*xi*gam
            lhs=F(V0*r,c*Q)+F(R0*gam,P_)
            rhs=F(kp*r*pow(c*xi,-1,M),M)
            assert (lhs-rhs).denominator==1
            N1+=1
            for gamma in range(s):
                A=(r*pow(c*xi,-1,M)+q*pow(q,-1,s)*gamma)%M
                for y in [-9,0,9]:
                    assert ((A+y)%q==0)==((r+c*xi*y)%q==0)
                    assert ((A+y)%s==0)==((r+c*xi*(y+gamma))%s==0)
                    gam_true=(-r*pow(c*xi,-1,s)-y)%s
                    lhs=sum(P(s,D)*(s*int((D-gam_true)%s==0)-1) for D in range(-4,5))
                    rhs=sum(P(s,D)*(s*int((r+c*xi*(y+D))%s==0)-1) for D in range(-4,5))
                    assert lhs==rhs
                    N2+=1
    w=[(1+j%4)*(-1 if j%3==0 else 1) for j in range(M)]
    wh=[sum(w[k]*e(F(-k*y,M)) for k in range(M))/M for y in range(M)]
    for A in range(M):
        a=sum(w[k]*e(F(k*A,M)) for k in range(M))
        qH=sum(w[k]*e(F(k*A,M)) for k in range(0,M,q))
        rhs=M*sum(wh[y]*(int((A+y)%q==0)-F(1,q)) for y in range(M) if (A+y)%s==0)
        assert abs(a-qH-rhs)<1e-8
        N3+=1
H,La,F1=map(F,(".0085",".1140",".1340"))
assert (H+La-F1)/2==F("-.00575")<F("-.0054")
assert F(".1500925")-F(".0550")<F(".1000")<La
print(dict(lifts=N0,translation=N1,centers=N2,Haar=N3))
