#!/usr/bin/env python3
"""Finite signed CRT, AP and progression checks for the all-active three-angle chart."""
from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def inv(a,m):return pow(a,-1,m)
def mobius(n):
    ans=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;ans=-ans
            if n%p==0:return 0
        p+=1
    return -ans if n>1 else ans
def U(d):return range(1,d) if d in (5,7,11) else tuple(u for u in range(1,d) if gcd(u,d)==1)
def crt2(a,d,b,m):return (a*m*inv(m,d)+b*d*inv(d,m))%(d*m)

crt=ram=mask=double=flat=tag=0
for d,qa,qb,r,t in ((5,7,11,13,17),(8,11,13,17,19),(9,7,11,13,17),(25,29,31,37,41)):
 q=qa*qb;P=r*t; m=q*P
 for delta3,delta4 in ((1,2),(-1,2),(1,-2),(-2,-1)):
   DD=crt2(inv(delta3,r),r,inv(delta4,t),t)
   for zz in (-2*d,-d,-4,-2,-1,1,2,4,d,2*d):
     assert gcd(zz,P)==1
     ell0=crt2(-q*zz*inv(d*delta3,r),r,-q*zz*inv(d*delta4,t),t)
     assert gcd(ell0,P)==1
     for hxi,s,v in product((-2,-1,1,2),(1,qa,qb),range(-7,8)):
       ellbase=ell0*inv(s,P)%P
       vshift=v-s*hxi*inv(q,d)
       for u in U(d):
          ell1=crt2(u,d,ellbase,P)
          lhs=(F(v*ell1,d*P)-F(s*ell1*hxi*inv(m,d),d))%1
          rhs=(F(u*vshift*inv(P,d),d)-F(v*(q//s)*zz*DD*inv(d*d,P),P))%1
          assert lhs==rhs
          crt+=1
       for div in [a for a in range(1,d+1) if d%a==0]:
           qp=q//s
           assert (vshift%div==0)==((qp*v-hxi)%div==0)
           g=gcd(v,div)
           if (qp*v-hxi)%div==0: assert gcd(hxi,div)==g
           ram+=1
       if zz%d or vshift%d:continue
       z1=zz//d;qp=q//s
       rho=(-qp*z1*DD)%P
       assert gcd(rho,P)==1
       assert (F(v*rho*inv(d,P),P)-F(v*rho,d*P))%1==F(-v*rho*inv(P,d),d)%1
       assert (v-hxi*inv(qp,d))%d==0
       assert (rho+qp*z1*DD)%P==0
       double+=1
     for s,hxi in product((1,qa,qb),(-2,-1,1,2)):
       qp=q//s
       v0=hxi*inv(qp,d)%d
       for z1 in (-2,-1,1,2):
          rho=(-qp*z1*DD)%P
          assert gcd(rho,P)==1
          assert (F(v0*rho*inv(d,P),P)-F(v0*rho,d*P))%1==F(-v0*rho*inv(P,d),d)%1
          assert (rho+qp*z1*DD)%P==0
          double+=1
     # t' reindex and complete its true finite mean independently of arithmetic shifts
     for u in U(d):
        for ell in (1,2,3,4,6,9):
           mean=sum(mobius(a) for a in range(1,d+1) if d%a==0 and ell%a==0)
           assert mean==int(gcd(ell,d)==1)
           flat+=1
# The exact double-spike left recovery carrier cannot vanish if rho is a true P-unit.
for P,rho,A,sc,y in product((13*17,17*19),(-4,-1,1,2),(-3,1,2),(3,5,11),(-2,0,1)):
   if gcd(A*rho,P)==1:assert P*sc*y-A*rho!=0
   mask+=1

want={
 (".0075","0"):("-40923/800000","-2943/320000","-799/16000","-14743/800000"),
 (".0006",".035"):("-40723/800000","-683/64000","-4251/80000","-20263/800000"),
 (".0100","0"):("-35923/800000","-743/320000","-679/16000","-12743/800000")}
nn=0
for (lim,av),check in want.items():
    out={}
    for s,z,q,B,b,g,h,l,ic in product(*(map(F,t) for t in [
       (".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903"),
       ("0",".0054"),("0",".00275"),("0",".023"),("0",lim),("0","1")])):
        nn+=1
        K=(s/2,z+q+s-1)[int(ic)]
        W=z-g;J=s-K-l;Ell=3*s+b-B-h-J
        Zy=W+s-B+b-h
        base=s-B-b-2*g+l;root=base-h/2;A=F(av)
        vals={'vsmall z-harmonic':root+(2*s-Ell+A-s+4*l)/2,
              'vsmall z-physical':root+(2*s-Ell+A-(W+J)/2+4*l)/2,
              'vsmall nonzero j':root+(2*s-Ell+A-s+W/2-J+4*l)/2,
              'zsmall':root+(2*s-Ell+F('.065')-Zy+l)/2,
              'vzero':root+(-W+l)/2+max(F(0),W/2-J)/2+F('.027835')/4,
              'tau error':base-J/2+max(F(0),W/2-J)/2,
              'minus progression gap':-(W+s-Ell-A)}
        for k,v0 in vals.items():out[k]=max(out.get(k,-100),v0)
    assert list(out.values())[:4]==list(map(F,check))
    assert out['vzero']<F('-.108') and out['tau error']<=F('-.0446525')
    assert out['minus progression gap']<F('-.08')
    print(lim,av,{k:str(v) for k,v in out.items()})
assert F(".0090")+F(".0260")+2*(F(".2899")-F(".300185"))-3*F(".0006")>=F(".0112")
assert F(".0165")+F(".2899")-F(".0054")-F(".300185")-F(".0006")>0
print("finite CRT, v/divisor, double-spike, t-mean, nonzero carrier :",crt,ram,double,flat,mask)
print(nn,"exact corners")
