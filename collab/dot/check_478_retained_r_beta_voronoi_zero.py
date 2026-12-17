from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

base=(146161,147033,147325,499179,60769,147650)
maxima={}
for v in product((-5,5),repeat=6):
    a,b,c,p,e,s=[x+y for x,y in zip(base,v)]
    nu=a+b+c; q=p+e; f=nu-q+s; h=nu+q+s-10**6
    checks={"outer_phys":2*h-3*s,"outer_zero":-s,
          "smallM_64x":32*(f-h)+7*(h+2*s),
          "cusp2":3*h+2*s+2*f-2*nu,
          "continuous_64x":96*f+128*h-64*nu-64*s+7*(h+2*s)}
    for i,j in product(range(3),repeat=2):
        if i+j:
            checks[(i,j)]=2*h+(3-i-j)*s+f-2*nu+max(0,500000-(4-j)*s)+max(0,f+h-i*s)
    for k,E in checks.items():
        maxima[k]=max(maxima.get(k,-10**10),E)
assert maxima["outer_phys"]==-146661
assert maxima["smallM_64x"]==-731973
assert maxima["cusp2"]==-84855
assert maxima["continuous_64x"] < -12800000
assert {k:v for k,v in maxima.items() if isinstance(k,tuple)}=={
    (0,1):-27820,(0,2):-27820,(1,0):-232510,(1,1):-323130,
    (1,2):-323130,(2,0):-408888,(2,1):-499508,(2,2):-499508}

def inv(x,p):
    return pow(x,-1,p) if p>1 else 0
def units(p):
    return [u for u in range(p) if gcd(u,p)==1]

r,rp,s,t=5,7,11,13
po=r*rp; Q=s*t; L=po*Q
counts=[0,0,0,0]
# Unit lift to two r slots, even when u contains r/r'.
for u,d,g,A in product((3,5,7,8,15,25,35,49,70),(1,2,3,4,7,8,9,11,17),
                        (1,2,3,4),(6,12,19,61)):
    if gcd(g,u*po)>1 or gcd(A*d,po)>1 or d%g!=u%g: continue
    for x in units(u):
        if (d*x-A*g)%u: continue
        cc=u*po
        X=[z for z in range(x,cc,u) if (d*z-A*g)%cc==0]
        assert len(X)==1 and gcd(X[0],cc)==1
        for p in (r,rp):
            Y=[z for z in range(x,u*p,u) if (d*z-A*g)%(u*p)==0]
            assert Y==[X[0]%(u*p)]
        assert gcd(u*r,u*rp)==u and lcm(u*r,u*rp)==cc
        counts[0]+=1
# p^2 shift gives its exact nontrivial linear character on each lift.
for p,v in product((3,5,7,11),(2,3,4)):
    pp=p**v; step=p**(v-1)
    for y in units(p):
        for x in units(step):
            left=[]
            for a in range(p):
                yy=x+a*step
                d=(2*p*yy+y*inv(yy,pp) -2*p*x-y*inv(x,pp))%pp
                assert d%step==0
                left.append(d//step)
            assert sorted(left)==list(range(p))
            counts[1]+=1
# All true n-marks: CRT local second starts 0, then cusp rescaling.
for u,B,D,k0,j in product((2,3,5,7,15,25,35),(1,r,rp,po),(1,s,t,Q),(1,2,3),(1,2,3)):
    if B*D==1 or gcd(u,B*Q)>1: continue
    n=B*D*j; cc=u*po; c=cc//B; R=B*Q//D
    old_v=n*inv(Q,cc)
    for p in (r,rp):
        if B%p==0:
            z=inv(cc//p,p)
            assert old_v*z%p==0
            assert sorted(k0*z*x%p for x in units(p))==list(range(1,p))
            counts[2]+=1
    left=sorted((k0*inv(B,c)*x+j*inv(Q//D,c)*inv(x,c))%c for x in units(c))
    right=sorted((k0*inv(R,c)*x+j*inv(x,c))%c for x in units(c))
    assert left==right and R*(po//B)==L//D
    counts[3]+=1
print(maxima,counts)
