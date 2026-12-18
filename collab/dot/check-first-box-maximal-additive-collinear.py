from fractions import Fraction as F
from math import gcd
from itertools import product

def divs(n): return [d for d in range(1,n+1) if n%d==0]
def mu(n):
    d=2; v=1
    while d*d<=n:
        if n%d==0:
            n//=d
            if n%d==0:return 0
            v=-v
        d+=1
    return -v if n>1 else v
crt=byv=recovered=[0,0]
vtests=[(35,11,2,3,13,17,19,1,2),(81,11,5,7,13,17,19,2,4),
        (49,13,2,3,17,19,23,1,2),(55,13,2,3,17,19,23,1,2)]
crt_count=weight=mobi=unit=0
divs_by_kind=[[0,0],[0,0]]
for v,p,a,b,s,t,px,g,A in vtests:
    c=v*p; Ag=A*g
    assert gcd(Ag*a*b*s*t*px,c)==1 and Ag%s
    for x in range(1,c):
        if gcd(x,c)>1: continue
        star=(p*pow(p,-1,v)*x)%c
        assert star%v==x%v and star%p==0
        for n,nu in product(range(-3,4),(1,2,5,7,19)):
            if gcd(nu,c)>1: continue
            orig=(p*pow(p,-1,v)*(nu*x+n*pow(x,-1,v))+
                 v*pow(v,-1,p)*(nu*x+n*pow(x,-1,p)))%c
            corr=(p*pow(p,-1,v)*(nu*x+n*pow(x,-1,v))+
                 v*pow(v,-1,p)*(n*pow(x,-1,p)))%c
            assert orig==(nu*x+n*pow(x,-1,c))%c
            assert corr==(nu*star+n*pow(x,-1,c))%c
            crt_count+=1
        z=(-Ag*pow(px*s*t*x,-1,c))%c
        assert gcd(z,c)==1
        y1,y2=a*t*z,b*s*z
        assert b*s*y1==a*t*y2
        for ell in divs(c):
            w=c//ell
            for tag,zs in enumerate((x,star)):
                for j in range(1,4):
                    D1=(zs%w)+j*w
                    assert D1>0
                    K=Ag+px*s*t*z*D1
                    assert K!=0 and K%s!=0
                    if not tag or ell%p==0:
                        assert K%w==0
                    else:
                        assert v%ell==0 and K%(v//ell)==0 and D1%p==0
                    divs_by_kind[tag][int(ell%p==0)]+=1
        unit+=1
    for nu in range(-c,c+1):
        assert sum(mu(ell) for ell in divs(c) if nu%ell==0)==int(gcd(nu,c)==1)
        mobi+=1
C=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),('.25995','.26005'),
                                           ('.199815','.20006'),('.5624','.5625')]]):
    h=x+y+d+q-1
    f=x+y+d-q
    C.append(f+h-y)
    assert f+h-y==2*x+y+2*d-1
assert max(C)==F('-.039730')
print(crt_count,unit,mobi,'two-term CRT tests, integer collinear pairs, unit Möbius checks')
print(divs_by_kind,'divisor recoveries by main/companion and p does/does not divide ell')
print(len(C),'exact corners',max(C))
