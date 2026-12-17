#!/usr/bin/env python3
from itertools import product
from fractions import Fraction
from math import gcd

CEN=(146161,147033,147325,499179,60769,147650)
ROWS=(
    (12000,600,-51422,-7223330),(14000,1400,-53822,-7097730),
    (16000,2200,-56222,-6972130),(18000,3000,-58622,-6846530),
    (20000,3800,-61022,-6720930),(22000,4600,-63422,-6595330),
    (24000,5400,-65822,-6469730),(26000,6300,-49022,-6324930),
    (28000,7100,-51422,-6199330),
)
def data():
    for sh in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=(x+y for x,y in zip(CEN,sh))
        nu,q=a+b+c,pi+eta
        f,h=nu-q+s,nu+q+s-10**6
        yield nu,s,f,h,2*s-h
tail=l0=-10**12
for g0,d0,goal,u_goal in ROWS:
    mm=[-10**12]*4
    for nu,s,f,h,r0 in data():
        for g,d,z in product((g0,f),(0,d0),(0,110000)):
            E0=128*(h+2*s-nu)-64*g+14*(f-g)+192*d-50*z
            now=(E0+max(0,128*d+64*(g-h+z)+32*s),
                 E0+max(0,128*(d+r0+z)-192*s),
                 E0,E0-64*s+64*max(0,g+r0-s+z))
            mm=list(map(max,zip(mm,now)))
            tail=max(tail,z-h)
            l0=max(l0,g+r0+z-2*s)
    assert mm==[goal]*3+[u_goal] and goal<0
    print((g0,d0),mm)
assert (tail,l0)==(-38087,-9876),(tail,l0)

def sqfree(a):
    return all(a%(i*i)!=0 for i in range(2,a+1))
wrap_count=0
zero_count=0
state_count=0
for p,d,a,w,J,B in product((35,77,143), range(2,11), range(1,13),
                           range(1,8), (1,4,9,15), (1,4,9,15)):
    if gcd(p,d*a*w)!=1 or not sqfree(a): continue
    g=gcd(a,d); A=a//g; D=d*d//g; M=w*D
    assert gcd(A,D)==1
    assert all(D%i==0 for i in range(2,d+1) if d%i==0 and
               all(i%j for j in range(2,i)))
    good=t0=0
    ts=set()
    for n,j in product(range(-J,J+1),range(-B,B+1)):
        if not n or (A*n-M*j)%p: continue
        t=(A*n-M*j)//p
        if t==0:
            assert gcd(n,d)>1
            t0+=1
        else:
            good+=1
            ts.add(t)
    assert len(ts)<=2*((A*J+M*B)//p)
    assert good <= len(ts) * min(2*B+1, (2*A*J)//M+1)
    # True scale envelope: for Y<=a p² and p/R>=1, the split
    # (aR+Y/p)*min(1+p/R,1+a p²/Y) is at most 4 a p.
    R=Fraction(p,B)
    for Y in (Fraction(a*p*R,2),a*p*R,Fraction(a*p*p,2),a*p*p):
        assert (a*R+Y/p)*min(1+p/R,1+a*p*p/Y) <= 4*a*p
    state_count+=1
    wrap_count+=good
    zero_count+=t0
assert wrap_count and zero_count
print("T_a / (a p²), L0/U powers in millionths:",tail,l0)
print("integer states, nonzero wraps, forced zero coefficients:",state_count,wrap_count,zero_count)
