#!/usr/bin/env python3
from collections import Counter
from itertools import product
from math import gcd

C=(146161,147033,147325,499179,60769,147650)
M=(
 (10000,3000,110000,-390622,-39818,-390622,-6538530),
 (12000,1000,105000,-475570,-301818,-518622,-6736530),
 (14000,1000,90000,-301570,-390622,-390622,-6818530),
 (16000,800,75000,-153170,-288222,-288222,-6926130),
 (19000,1000,25000,-70622,-70622,-70622,-7408530),
 (20000,500,20000,-70622,-70622,-70622,-7478530),
 (21000,300,10000,-32222,-32222,-32222,-7580130),
 (21500,0,8000,-38622,-38622,-38622,-7614530),
)
H=(
 (19000,1200,-61120,-7706176),(20000,800,-48320,-7693376),
 (21000,300,-48320,-7693376),(21500,0,-54720,-7699776),
)
def corners():
    for sh in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=(x+dx for x,dx in zip(C,sh))
        nu,q=a+b+c,pi+eta
        f,h=nu-q+s,nu+q+s-10**6
        yield nu,s,f,h,2*s-h

for dm,xm,zm,*goal in M:
    mm=[-10**12]*4
    for nu,s,f,h,r in corners():
        for g,d,x,z in product((28000,f),(0,dm),(0,xm),(0,zm)):
            B=128*(h+2*s-nu+x)-64*g+14*(f-g)+64*d-50*z
            vals=(B+max(0,128*d+64*(g-h+z)+32*s),
                  B+max(0,128*(d+r+z)-192*s),B,
                  B-64*s+64*max(0,g+r-s+z))
            mm=list(map(max,zip(mm,vals)))
    assert mm==goal and max(mm)<0
    print("M",dm,xm,zm,mm)

for dm,xm,reg,unit in H:
    mm=[-10**12]*4
    for nu,s,f,h,r in corners():
        for g,d,x,z in product((0,f),(0,dm),(0,xm),(0,110000)):
            B=128*(h+2*s-nu+x-z)-64*f+64*d
            vals=(B+max(0,128*d+64*(g-h+z)+32*s+39000),
                  B+max(0,128*(d+r+z)-192*s+7000),B,
                  B+64*(g-s+z))
            mm=list(map(max,zip(mm,vals)))
    assert mm==[reg,reg,reg,unit] and max(mm)<0
    print("H",dm,xm,mm)

omega_cases=0
for d in range(2,500):
    u=[x for x in range(d) if gcd(x,d)==1]
    sq=Counter(pow(x,2,d) for x in u)
    q=d; w=0
    for p in range(2,d+1):
        if q%p==0:
            w+=1
            while q%p==0:
                q//=p
    assert len(set(sq.values()))==1
    assert max(sq.values())<=2**(w+1)
    for j in range(2,11):
        assert sum(pow(x,j,d)==1 for x in u)<=j**(w+1)
        omega_cases+=1
print("finite square fibers and fixed-order group checks:",omega_cases)
