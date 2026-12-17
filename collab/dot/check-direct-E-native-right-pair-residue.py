from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,m): return pow(a,-1,m)

def check_pair():
    ncheck=shift=0
    for u,r,p,q,p1,q1 in [(5,11,13,17,19,23),(7,13,17,19,23,29),(11,17,19,23,29,31)]:
        Q,Q1=p*q,p1*q1
        vlist=(-2,-1,1,2)
        for a,b,c,d in product(vlist,repeat=4):
            n,n1=a*q+b*p,c*q1+d*p1
            z=n*inv(Q,r)%r
            if (n1+z*Q1)%r: continue
            nu,nu1=(n-z*Q)//r,(n1+z*Q1)//r
            assert gcd(nu,Q)==gcd(nu1,Q1)==1
            assert (n*inv(r*Q,u)+n1*inv(r*Q1,u)-nu*inv(Q,u)-nu1*inv(Q1,u))%u==0
            assert F(nu,Q)+F(z,r)==F(n,r*Q)
            assert F(nu1,Q1)-F(z,r)==F(n1,r*Q1)
            assert (a-z*p)%r!=0 and ((a-z*p)*q+b*p)%r==0
            # The real Fourier-shear phase plus the reciprocal finite phase.
            for x,j in product(range(1,u),range(4)):
                Y=x+u*j
                lhs=F(nu*Y*inv(Q,u),u)
                rhs=F(-nu*Y*inv(u,Q),Q)+F(-z*Y,r*u)+F(n*Y,r*u*Q)
                assert (lhs-rhs).denominator==1
                shift+=1
            ncheck+=1
    return ncheck,shift

def check_topology():
    tuples=two=0
    for r in (5,7,11,13,17):
        for t1,t2,t3 in product(range(1,r),repeat=3):
            t4=(-t1-t2-t3)%r
            if not t4: continue
            ts=[t1,t2,t3,t4]
            pairs=[(0,1,2,3),(0,2,1,3),(0,3,1,2)]
            events=[((ts[a]+ts[b])%r==0 and (ts[c]+ts[d])%r==0) for a,b,c,d in pairs]
            s=sum(events)
            assert s<=2
            if s==2:
                assert sorted(ts)==sorted([t1,t1,(-t1)%r,(-t1)%r])
                two+=1
            assert int(s>0)==s-s*(s-1)//2
            tuples+=1
    return tuples,two

def check_corners():
    a=[]
    for z,s,q in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),(F(".5624"),F(".5625"))):
        h=z+s+q-1
        a.append(3*h-2*z)
    m=max(a)
    assert m==F("-.121895") and m+F(".1218")==F("-.000095")
    return str(m),str(m+F(".1218"))

if __name__=="__main__":
    print("digit matches, exact sheared reciprocal phases:",check_pair())
    print("right residue tuples, double pair intersections:",check_topology())
    print("exact corners:",check_corners())
