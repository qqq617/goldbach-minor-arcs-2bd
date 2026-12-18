from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
theta=F(7,64); a=F(".018"); worst={}
for x,y,d,pi,e in product(*frame):
    N=x+y; B=pi+e-d; U=N-B; H=N+d+pi+e-1; G=U-a
    base=a+B+G-2*N
    assert 1+U+(H+2*d)-2*(N+d+d)==0
    assert H<d and U<d and H+2*d<3*d
    v=dict([
        ("one main",-d),("one seed",H-d),("one carrier zero",H-N-d),
        ("one empty both-zero ceiling",2*H-N-d),
        ("both main",-2*d),("both seed",H-2*d),
        ("both one carrier zero",H-N-2*d),("both two carrier zeros",2*H-N-2*d),
        ("mixed all-spectra high",base+U/2+H+theta),
        ("mixed all-spectra low",base+U/2+H/2+2*d*theta+theta),
        ("third-right-prime gap",U-d),
    ])
    for k,b in v.items(): worst[k]=max(worst.get(k,b),b)
for k,b in worst.items():
    assert b<0
    print(k,f"{float(b):.12f}",str(b))

r,rp,p,pp=5,7,11,13
R=r*rp; S=p*pp; Q=R*S; q1=p*r; q2=pp*rp
one=both=mixed=single_zero=double_zero=divisor_checks=0
for nu,w,ag,A in product(range(2,28),range(16,44),(2,3,4),range(11,64)):
    if gcd(w,Q*ag*nu)>1 or gcd(A,Q)>1:continue
    v=w+ag*nu
    if gcd(v,rp)>1: continue
    c=rp*w
    b=w*pow(ag,-1,c)%c
    x=(nu+b)%c
    assert gcd(x,c)==1
    for k in (-3,0,4,17):
        assert (F(k*(x-nu),c)-F(k*pow(ag,-1,rp),rp)).denominator==1
    for h1,h2 in ((1,1),(-3,2),(4,-1),(0,2),(1,0),(0,0)):
        n=h1*q2-h2*q1
        # This equality is after the r factor, so it tests artificial digit
        # zero cases too without asserting a Ramanujan factor on those cases.
        before=F(A*n*pow(S*r*x,-1,c),c)-F(A*n,nu*Q*w)
        after=F(-A*ag*h1*pow(w,-1,p*r*v),p*r*v)-F(A*h1,nu*p*r*v)
        after+=F(A*ag*h2*pow(rp*w,-1,pp*v),pp*v)+F(A*h2,nu*pp*rp*v)
        assert (before-after).denominator==1
        one+=1
        before2=F(A*n*pow(Q*nu,-1,w),w)-F(A*n,nu*Q*w)
        after2=F(-A*h1*pow(w,-1,nu*p*r),nu*p*r)+F(A*h2*pow(w,-1,nu*pp*rp),nu*pp*rp)
        assert (before2-after2).denominator==1
        both+=1
    e1=-A*ag*pow(w,-1,p*r*v)%(p*r*v)
    e2=A*ag*pow(rp*w,-1,pp*v)%(pp*v)
    assert (e1*nu-A)%v==0 and (e2*rp*nu+A)%v==0
    for qj,qmod,sgn in ((e1,p*r*v,-1),(e2,pp*v,1)):
        for i in (-3,-1,0,2):
            u=qj+i*qmod
            if sgn==-1:
                carrier=u*w+A*ag
                assert carrier%(p*r)==0
                if not carrier:
                    assert A%w==0 and u==-A*ag//w
                    single_zero+=1
            else:
                carrier=u*rp*w-A*ag
                assert carrier%pp==0
                assert carrier!=0
            divisor_checks+=1
    e3=-A*pow(w,-1,nu*p*r)%(nu*p*r)
    e4=A*pow(w,-1,nu*pp*rp)%(nu*pp*rp)
    assert (e3*w+A)%(p*r)==0 and (e4*w-A)%(pp*rp)==0
    if A%w==0:
        assert (-A//w-e3)%(nu*p*r)==0 and (A//w-e4)%(nu*pp*rp)==0
        double_zero+=1
    for k,z in product((-5,0,4),(-11,1,3,8)):
        if gcd(z,c)>1:continue
        zp=p*z%c
        lhs=F(p*k*z+A*pow(S*r*z,-1,c),c)
        rhs=F(k*zp+A*pow(pp*r*zp,-1,c),c)
        assert (lhs-rhs).denominator==1
        mixed+=1
assert single_zero and double_zero
print("one and both reciprocity phases:",one,both,
      "mixed scaling:",mixed,"carrier congruences:",divisor_checks,
      "single possible zero:",single_zero,"double possible zeros:",double_zero)
