from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def divs(n): return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    s=1
    for p in range(2,n+1):
        if n%p: continue
        n//=p
        if n%p==0: return 0
        s=-s
    return s

det=zero=mob=cond=span=0
# Original slopes for native primitive directions and every active subset.
for f in (2,3,6,10):
    pp=(7,11,13,17)
    for r0,xi0 in product(range(-7,8),range(1,6)):
        if gcd(r0,xi0)!=1 or gcd(f*xi0,prod(pp))!=1: continue
        z=[(-r0*pow(f*xi0,-1,p))%p for p in pp]
        for bits in product((0,1),repeat=4):
            P=prod(p for p,a in zip(pp,bits) if a)
            records={}
            for r,xi in product(range(-19,20),range(-12,13)):
                if not xi or gcd(r,f)!=1 or not all((r+f*xi*zz)%p==0
                    for p,zz,a in zip(pp,z,bits) if a): continue
                D=r*xi0-xi*r0
                assert D%P==0
                if D==0:
                    assert gcd(r0,f)==1
                    zero+=1
                if D in records:
                    R,X=records[D]
                    h=(xi-X)//xi0
                    assert xi-X==h*xi0 and r-R==h*r0
                    span+=1
                records[D]=r,xi
                det+=1
# Original d-unit Möbius, exact ft/b and exact y residue after conductor reduction.
for f,t,nu in product((2,3,5,6,10,15,30),range(1,32),range(-13,14)):
    if not nu: continue
    d=f*t
    assert sum(mu(b) for b in divs(gcd(d,nu)))==int(gcd(d,nu)==1)
    mob+=1
    for b in divs(gcd(d,nu)):
        if mu(b)==0: continue
        u=gcd(b,f)
        v=b//u
        assert gcd(v,f)==1 and t%v==0 and d//b==(f//u)*(t//v)
        Db=d//b
        Q=101
        xi=7
        res=(xi*pow(Q,-1,f//u))%(f//u) if f//u>1 else 0
        for y in range(-13,14):
            if (Q*y-xi)%Db==0:
                assert y%(f//u)==res
                assert (Q*y-xi)%Q!=0
                cond+=1
# If the original direction is f-unit, an a_r factor in a synthetic first
# coordinate is necessarily a factor of its actual scalar multiple.
short=0
for f,r0,xi0,n in product((2,3,5,6,10,15,30),range(-13,14),range(1,9),range(-21,22)):
    if not n or gcd(r0,f)!=1 or gcd(r0,xi0)!=1: continue
    for ar in divs(f):
        if n*r0%ar==0:
            assert n%ar==0 and n*xi0%ar==0
            short+=1

S0,S1,X0,B0=map(F,(".299890",".300185",".450925",".289900"))
nonraw=F("1.0300")-4*S0
unitraw=F(".2210")-X0
front=5*S1/4-B0
assert F(".354580")-F(".134000")==F(".220580")<F(".2210")
assert F(".674525")-F(".170000")==F(".504525")<F(".5050")
assert 2*S1-F(".075155")==F(".525215") < F("1.0300")
assert (nonraw,unitraw,front)==(F("-.169560"),F("-.229925"),F(".08533125"))
unit=front+unitraw/2
nonlarge=front+(nonraw-F(".0160"))/2
nonsmall=front+nonraw/2+F(".0160")-F(".027340")
assert (unit,nonlarge,nonsmall)==tuple(map(F,("-.02963125","-.00744875","-.01078875")))
print(dict(det=det,zero=zero,span=span,nu_mobius=mob,conductor_residue=cond,refined_multiples=short,
           unit=str(unit),nonunit_large=str(nonlarge),nonunit_small=str(nonsmall)))
