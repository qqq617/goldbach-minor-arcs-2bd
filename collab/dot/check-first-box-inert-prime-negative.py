from fractions import Fraction as F
from itertools import product
from math import gcd

def cm(n,p):
    return p-1 if n%p==0 else -1

def center(x,n):
    return (x+n//2)%n-n//2

crt=split=peaks=axis=murows=0
for d,q,p in [(3,5,7),(5,7,11),(7,11,13),(11,13,17)]:
    L=q*p; c=d*L
    for mu,n,x in product(range(1,21),range(-11,12),range(1,40)):
        if gcd(x,c)>1 or gcd(mu,L)>1: continue
        exp=(d*mu*x+n*pow(x,-1,c))%c
        e1=L*pow(L,-1,d)*n*pow(x,-1,d)
        e2=d*(mu*x+pow(d,-1,L)*n*pow(x,-1,L))
        assert (e1+e2)%c==exp
        # Exact sign in the bracket correction.
        assert cm(n,p)==p*int(n%p==0)-1
        if n%p==0:
            assert cm(mu,p)+F(cm(n,p),p-1)==0
        crt+=1
    for z in range(-L,L+1):
        sign=1-int(z%q==0)-int(z%p==0)+int(z%L==0)
        assert sign==int(gcd(z,L)==1)
        murows+=1
    for n in range(-3*L,3*L+1):
        assert cm(n,d)==d*int(n%d==0)-1
        split+=1

for d,q,p,a,b,s,t,px,g,A in [
        (11,101,103,3,5,13,17,7,2,2),
        (13,97,107,5,7,11,17,19,2,4),
        (29,107,101,3,7,19,23,31,5,4),
        (41,109,103,5,7,13,19,37,3,2)]:
    L=p*q; c=d*L
    assert gcd(A*g*d*px*s*t*a*b,L)==1
    for x in range(1,L):
        if gcd(x,L)>1: continue
        R=A*g*pow(d*px*s*t*x,-1,L)%L
        y1=center(-a*t*R,L);y2=center(-b*s*R,L)
        assert gcd(y1,L)==gcd(y2,L)==1
        B=b*s*y1-a*t*y2
        assert B%L==0
        xin=(-A*g*pow(d*px*s*y1,-1,L)*a)%L
        assert xin==x
        if B:
            assert B%q==B%p==0
        else:
            assert y1%(a*t)==y2%(b*s)==0
            z=y1//(a*t)
            assert z==y2//(b*s) and gcd(z,L)==1
            for j in range(-2,3):
                D1=x+j*L
                n=A*g+d*px*s*t*z*D1
                assert n!=0 and n%q==n%p==0
                axis+=1
        peaks+=1
assert axis>0

A=F('.018'); rows=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),('.25995','.26005'),
                                          ('.199815','.20006'),('.5624','.5625')]]):
    h=x+y+d+q-1
    nu=x+y
    rows.append((x-y,F('.148')-x,x+F('2.5')*y+2*q-2,
                  h+y-nu-A-d,h-nu-A,nu+2*d-1))
assert list(map(max,zip(*rows)))==list(map(F,[
    '-.109900','-.001950','-.074825','-.195450','-.255440','-.189780']))
print(crt,split,peaks,axis,murows,'CRT, inert splits, peak locks, axis checks and unit Möbius')
print(len(rows),'exact corners',list(map(max,zip(*rows))))
