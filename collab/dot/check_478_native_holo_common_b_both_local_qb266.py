from fractions import Fraction as F
from math import gcd
from itertools import product
row=0
for r,s,rp,t,qb in ((3,5,7,11,13),(5,7,11,13,9),(7,11,13,17,25)):
    p=r*s
    for A,g,sg,eps,nu in product((2,4),(1,2),(-1,1),(-1,1),(1,2,4,5)):
        if gcd(A*nu,p*qb)!=1: continue
        C=g*sg*qb
        vr=-A*nu*pow(s*qb,-1,r)
        vs=-A*nu*pow(r*qb,-1,s)
        vb=-A*nu*pow(p,-1,qb)
        for L0,flag,B,k in product((1,t,2*t),(0,1),(1,2,4,8),range(-3,4)):
            if gcd(L0,p)!=1 or gcd(B,qb*s)!=1:continue
            L=L0*(rp if flag else 1)
            d0=0 if not flag else L0*pow(L0,-1,rp)*pow(C,-1,rp)*B%L
            for z in range(0,p,max(1,p//8)):
                w=d0+L*((z-d0)*pow(L,-1,p)%p)
                assert w%L==d0 and w%p==z
                assert (F(k*w,p*L)-F(k*pow(p,-1,L)*d0,L)-F(k*pow(L,-1,p)*z,p)).denominator==1
            for hs,hr in product(range(1,s,2),range(1,r,2)):
                us=-eps*sg*nu*pow(r*hs,-1,s)
                ar=-eps*sg*nu*pow(s*hr,-1,r)+k*pow(s*L,-1,r)
                choose=(us+k*pow(r*L,-1,s))%s==0
                assert choose==((k-eps*sg*nu*L*pow(hs,-1,s))%s==0)
                if choose: assert k%s
                Cinv=pow(C,-1,r)
                for z in range(r):
                    x=(B-C*z)%r
                    if not x:continue
                    a1=F(vr*pow(x,-1,r)+ar*z,r)
                    a2=F(vr*pow(x,-1,r)-ar*Cinv*x+ar*Cinv*B,r)
                    assert (a1-a2).denominator==1
                    row+=1
            q=qb*s
            vv=(vb*s+vs*qb)%q
            assert gcd(vv,q)==1
            fst=F(vb*pow(B,-1,qb),qb)+F(vs*pow(B,-1,s),s)
            snd=F(vv*pow(B,-1,q),q)
            assert (fst-snd).denominator==1
print("CRT selectors/local phase:",row)

from itertools import product
b=(146161,147033,147325,499179,60769,147650)
W=[]
for ds in product((-5,5),repeat=6):
 a,b1,c,pi,eta,S=[x+y for x,y in zip(b,ds)]
 N=a+b1+c;q=pi+eta;H=N+q+S-10**6;FF=N-q+S;I=2*S-H
 G=266000;cut=151000
 # All numerators are twice the millionth exponent.
 W.append((5*G+12*S-2*I-2*10**6-(10**6+144000-FF)+2*cut,
           3*G+8*S-2*I+2*FF-2*10**6,
           2*(G+2*S-10**6-cut)+(2*10**6-2*q+2*S+3200),
           2*(G+4*S-10**6)))
print(tuple(max(x[j] for x in W) for j in range(4)))
assert tuple(max(x[j] for x in W) for j in range(4))==(-6235,-258624,-746,-286760)