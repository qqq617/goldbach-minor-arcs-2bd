from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(x,m):
    return pow(x,-1,m)

def crt(rows):
    c=1
    for _,m in rows:
        assert gcd(c,m)==1
        c*=m
    return sum(a*(c//m)*inv(c//m,m) for a,m in rows)%c

A=107
left=[73,79,83,89,97,101,103]
right=[127,131,137,139]
roles=["v","a","b","d"]
phases=images=short=0
role_counts={}
for J,choices,p,r in product([1,2,4],product(roles,repeat=2),right,right):
    if p==r:
        continue
    D,B=5,3
    parts={role:1 for role in roles}
    parts["v"]=J
    for s,role in zip([D,B],choices):
        parts[role]*=s
    v,a,b,d0=[parts[ch] for ch in roles]
    ell=v*a*b*d0
    if ell>=min(left):
        continue
    for u,d in product(left,repeat=2):
        if u==d or (u-d)%v:
            continue
        gp=(u-d)//v
        assert gcd(gp,d)==1
        c=d0*b*u*r
        I=inv(a*d*p,c)
        n=A*(1+v*gp*a*p*I)
        assert n%u==0
        mA=n//u
        assert (u*mA-A)%(v*a*p)==0
        assert (d*mA-A)%(v*b*r)==0
        assert (mA-A*inv(d,d0))%d0==0
        step=v*a*b*p*r
        J0=(-A*inv(d*step,d0))%d0
        m0=mA+J0*step
        assert m0%d0==0 and (u*m0-A)%(v*a*p)==0 and (d*m0-A)%(v*b*r)==0
        x=crt([(A*gp*inv(a*d,u*b*r),u*b*r),(-A*inv(v*a,d0),d0)])
        assert (x+A*inv(v*a,u))%u==0
        assert (-A*inv(x,u))%u==v*a
        assert (x*a*d-A*gp)%(u*r)==0
        images+=1
        for k in [-9,-6,-3,-1,1,3,6,9]:
            mod=ell*p*r
            whole=u*mod
            rhs=A*k+(whole//c)*k*x*inv(p,c)
            assert (u*k*m0-rhs)%whole==0
            phases+=1
            if k%B==0:
                j=k//B
                if c%B==0:
                    cp=c//B
                    xp=x%cp
                    assert (k*x*inv(p,c)-B*j*xp*inv(p,cp))%c==0
                else:
                    assert (k*x*inv(p,c)-j*(B*x%c)*inv(p,c))%c==0
                short+=1
        role_counts[choices]=role_counts.get(choices,0)+1
assert set(role_counts)==set(product(roles,repeat=2))

z0,z1,s0,s1,q0,q1,d0,d1,b0,b1=map(
    F,[".28995",".29005",".29989",".300185",".5624",".5625",
       ".199815",".20006",".05983",".0625"])
assert (s1+3*q1-2)==F("-.012315")  # previous same-unit comparison, not reused
assert (z1+2*s1+2*q1-2-b0)/4==F("-.0111025")
assert (2*z1+s1+2*q1-2)/4 - b0/2==F("-.02859375")
assert (2*z1+s1+2*q1-2-d0+b1)/4==F("-.0330075")
assert z1+s1+d1+b1==F(".852795") < 3*s0
assert z1+2*s1+q1-s1-1==F(".152735")<d0
print(f"{phases} exact branch CRT phases, {images} inverse coordinate checks, "
      f"{short} P0-multiple reductions, all 16 assignments and six exact corners passed")
