from fractions import Fraction as F
from itertools import product
from math import gcd

r,s,t1,t2=5,7,11,13
count=0
sgns=set()
for J,k,n,Ae,d,e,delta in product(range(-7,8),(-4,-3,-1,1,3,4),
                                    (-7,-3,1,2,5),(1,3),(1,2),(1,3),(1,2)):
    Jp=J+k*n
    if not J or not Jp or gcd(J,Jp)!=1 or gcd(J,k)!=1:
        continue
    if gcd(J,r*t1)>1 or gcd(Jp,s*t2)>1:
        continue
    if gcd(k*Ae*d*e*delta,r*s*t1*t2)>1:
        continue
    m=t2*abs(J)
    base=-(k*Ae)*pow(t1*Jp,-1,m)%m
    val=Jp*t1*base+k*Ae
    assert val%(J*t2)==0
    bp=val//(J*t2)
    assert (bp-k*Ae*pow(t2*J,-1,t1*abs(Jp)))%(t1*abs(Jp))==0
    beta=pow(r*s,-1,delta*e) if delta*e>1 else 0
    Lbeta=(1-r*s*beta)//(delta*e)
    for h,b in ((1,1),(-3,2),(4,3)):
        ab=Ae*d*e
        z=-h*b*k*(ab//e)*pow(r*Jp,-1,s*abs(J))
        zp=h*b*k*(ab//e)*pow(s*J,-1,r*abs(Jp))
        for j in (-2,0,1,F(1,3),F(-2,7)):
            f=base+t2*J*j
            fp=bp+t1*Jp*j
            W=d*t1*f
            Wp=d*t2*fp
            assert J*t2*fp-Jp*t1*f==k*Ae
            C=F(h*b,delta)*(beta-F(1,r*s))
            phase1=F(Lbeta*z,s*J)+C*W/(e*J)
            phase2=F(Lbeta*zp,r*Jp)+C*Wp/(e*Jp)
            assert (phase1-phase2).denominator==1
            if not isinstance(j,F):
                rr=(-b*W*pow(delta*e*J,-1,r))%r
                ss=(-b*Wp*pow(delta*e*Jp,-1,s))%s
                root=(rr*s*pow(s,-1,r)+ss*r*pow(r,-1,s))%(r*s)
                assert (phase1-F(h*root,r*s)).denominator==1
            count+=1
        sgns.add((J>0,Jp>0,k>0))
assert len(sgns)==8
print(count,len(sgns))
