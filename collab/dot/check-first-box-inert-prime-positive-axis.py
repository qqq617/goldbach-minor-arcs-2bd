from fractions import Fraction as F
from itertools import product
from math import gcd

def center(x,n): return (x+n//2)%n-n//2
def rama(p,n): return p-1 if n%p==0 else -1
rows=peaks=axis=units=0
for d,q,p,a,b,s,t,px,A,g in [
    (3,11,13,5,7,17,19,23,2,2),
    (5,13,11,3,7,17,19,23,2,2),
    (13,5,11,3,7,17,19,23,2,2),
    (17,7,19,3,5,11,13,23,2,2),
    (7,19,17,3,5,11,13,23,2,2)]:
    L=q*p; c=d*L
    assert gcd(Ag:=A*g,c)==1 and gcd(a*b*s*t*px,c)==1
    for J in range(-2*c,2*c+1):
        B=F(rama(p,Ag*J),p-1)
        assert B==-F(1,p-1)+F(p,p-1)*int(J%p==0)
        assert rama(d,Ag*J)+1==d*int(J%d==0)
        rows+=1
    for x,theta in product(range(1,L),range(d)):
        if gcd(x,L)>1: continue
        R=Ag*pow(d*px*s*t*x,-1,L)%L
        y1=center(-a*t*(d*R+L*theta),c)
        y2=center(-b*s*(d*R+L*theta),c)
        assert gcd(y1,L)==gcd(y2,L)==1
        assert (b*s*y1-a*t*y2)%c==0
        assert (-y1*pow(a*t*L,-1,d))%d==theta
        assert (-Ag*a*pow(px*s*y1,-1,L))%L==x
        peaks+=1
        if b*s*y1==a*t*y2:
            z=y1//(a*t)
            assert y1==a*t*z and y2==b*s*z and gcd(z,L)==1
            for j in (-1,0,1,2):
                D1=x+L*j
                F0=Ag+px*s*t*z*D1
                assert F0!=0 and F0%q==F0%p==0
                axis+=1
    for mu in range(-L,L+1):
        C=1-int(mu%q==0)-int(mu%p==0)+int(mu%L==0)
        assert C==int(gcd(mu,L)==1)
        units+=1
assert axis>0

alpha=F('.018'); T=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),('.25995','.26005'),
                                           ('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y; h=nu+d+q-1; f=nu+d-q
    assert x<h<y
    T.append((x+F('2.5')*y+2*q-2,F('1.5')*x+y+q-1-d,
              h-alpha-d,h-alpha-y,f+h-y))
assert list(map(max,zip(*T)))==list(map(F,[
         '-.074825','-.152190','-.045400','-.105390','-.039730']))
print(rows,peaks,axis,units,'Ramanujan signs, peak maps, exact returned-axis locks, unit corrections')
print(len(T),'exact corners',list(map(max,zip(*T))))
