from fractions import Fraction as F
from itertools import product
from math import gcd

def inv(a,p): return pow(a,-1,p)
def crt(a,b,m,p):
    return a%m if p==1 else (a+m*((b-a)*inv(m,p)%p))%(m*p)
def minor(A,B): return A[0]*B[1]-A[1]*B[0]
def nearest(q,a,c):
    u=((c-a)/q).__floor__()
    return min((a+q*u,a+q*(u+1)),key=lambda y:abs(y-c))

rows=affine=shared=indices=opposite=0
for p,U,V in ((1,11,13),(3,5,7),(5,7,11)):
    P=U*V
    N=p*P
    Q,Qp=p*U,p*V
    d=4
    for c,Z,mr,z,zp in product((1,2),range(1,6),(-2,-1,1,2),(-1,0,1),(1,2)):
        if p>1 and (z-zp)%p==0: continue
        R=(P-c*Z*mr,-c*Z)
        X=(mr,1)
        assert minor(R,X)==P
        if p==1:
            La=Lb=(0,0)
        else:
            La=tuple((-(ri+c*zp*xi)*inv(c*(z-zp),p))%p for ri,xi in zip(R,X))
            Lb=tuple((xi-a)%p for xi,a in zip(X,La))
            assert minor(La,Lb)%p
        def Fy(y):
            return minor(R,y)%U==0 and minor(X,y)%U==0 and minor(La,y)%p==0
        def Fk(k):
            return minor(R,k)%V==0 and minor(X,k)%V==0 and minor(Lb,k)%p==0
        assert sum(Fy(y) for y in product(range(Q),repeat=2))==Q
        assert sum(Fk(k) for k in product(range(Qp),repeat=2))==Qp
        indices+=2
        for l,v,A0 in product(range(-3,4),range(-2,3),(-1,1,3)):
            T=tuple(xi*l+ri*v for xi,ri in zip(X,R))
            A=tuple(crt(t,la*(l-c*z*v),U,p) for t,la in zip(T,La))
            centers=tuple(-Q*(F(A0*xi*inv(N,d),d)%1) for xi in X)
            y=tuple(nearest(Q,(a*inv(V,Q))%Q,ct) for a,ct in zip(A,centers))
            assert all((V*yi-a)%Q==0 and abs(yi-ct)<=F(Q,2) for yi,a,ct in zip(y,A,centers))
            assert all((t-V*yi)%U==0 for t,yi in zip(T,y))
            k=tuple((t-V*yi)//U for t,yi in zip(T,y))
            kc=tuple(-F(V,U)*ct for ct in centers)
            assert all(F(ki)-kci==F(t,U)-F(V,U)*(yi-ct)
                       for ki,kci,t,yi,ct in zip(k,kc,T,y,centers))
            affine+=2
            assert Fy(y) and Fk(k)
            if p>1:
                assert all((V*yi-la*(l-c*z*v))%p==0 for yi,la in zip(y,La))
                assert all((U*ki-lb*(l-c*zp*v))%p==0 for ki,lb in zip(k,Lb))
                shared+=4
            for w,M,O,oo in ((y,U,V,zp),(k,V,U,z)):
                rh=-minor(R,w)//M
                xi=minor(X,w)//M
                assert (rh-c*Z*xi)%O==0 and (rh-c*oo*xi)%p==0
                opposite+=1
            rows+=1

S0,S1=F(".299890"),F(".300185")
assert F("1.350")-4*S0==F(".150440")
assert 2*S1-F(".001090")+F(".3375")==F(".936780")<4*S0
both=F(".6750")+F("1.350")-8*S0
one=F(".6500")+F(".1730")-4*S0
assert (both,one)==(F("-.374120"),F("-.376560"))
base=(F(".0085")-F(".1340"))/2+F(".1500925")
assert (base+both/4,base+one/4)==(F("-.0061875"),F("-.0067975"))
assert F(".749815")-F(".1730")<F(".5780")
assert F(".599280")-F(".1730")<F(".4280")
assert F(".1700")-F(".1730")==F("-.0030")
print(dict(exact_rows=rows,affine_centers=affine,shared_lines=shared,
           factor_indices=indices,opposite_maps=opposite,both=str(both),one=str(one)))
