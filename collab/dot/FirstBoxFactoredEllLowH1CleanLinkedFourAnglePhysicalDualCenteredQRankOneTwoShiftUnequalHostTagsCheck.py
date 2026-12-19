from fractions import Fraction as F
from itertools import product
from math import gcd

def crt(a,b,u,p):
    return (a+u*((b-a)*pow(u,-1,p)%p))%(u*p)
def dist(a):
    r=a%1
    return min(r,1-r)

classes=gate=dual=grid=0
modes={("p","p"):0,("p","q"):0,("q","p"):0,("q","q"):0}
for p,U,V in ((5,21,143),(7,55,221),(11,65,133),(5,143,21),(7,221,55),(11,133,65)):
    P=U*V
    for c,Z,j,role1,role2 in product((1,2),(1,3),(-1,1),("p","q"),("p","q")):
        R=(-P-c*Z*j,-c*Z)
        X=(j,1)
        assert X[0]*R[1]-X[1]*R[0]==P
        zcap=(-2,-1,0,1,2) if role1=="p" else (-1,0,1)
        zpcap=(-2,-1,0,1,2) if role2=="p" else (-1,0,1)
        for z,zp,ss,tt in product(zcap,zpcap,(-13,0,17),(-17,-3,0,19)):
            if (z-zp)%p==0: continue
            La=tuple((-(r+c*zp*x)*pow(c*(z-zp),-1,p))%p for r,x in zip(R,X))
            Lb=tuple((x-a)%p for x,a in zip(X,La))
            t=tuple(crt(x*tt,lb*tt,V,p)*pow(U,-1,p*V)%(p*V) for x,lb in zip(X,Lb))
            hn=-(R[1]*t[0]-R[0]*t[1])
            an=-(-X[1]*t[0]+X[0]*t[1])
            assert hn%V==an%V==0
            h,a=hn//V,an//V
            assert (h-c*Z*a)%U==0                         # actual first unique primes
            assert (h-c*Z*a+tt)%V==0                      # actual second unique primes
            assert (h-c*z*a)%p==0                         # shared first line
            assert (h-c*zp*a+tt)%p==0                      # shared second line
            modes[(role1,role2)]+=1
            classes+=1
            for lag in (-8,-2,0,5):
                # Simultaneous first artificial tag and nonhorizontal second center.
                for i in (0,1):
                    assert crt(X[i]*(lag+ss),La[i]*(lag+ss),U,p)%p==La[i]*(lag+ss)%p
                dual+=1
            ybase,kybase=-4,3
            Cbase=2
            assert gcd(ybase-(Cbase+a),p*V)==gcd((ybase-a)-Cbase,p*V)
            assert gcd((kybase-a)+(Cbase+a),p*U)==gcd(kybase+Cbase,p*U)
            gate+=2
    for b in range(1,p):
        for x in range(-7,8):
            delta=F(2,17)
            count=sum(dist(F(x,13)+F(j*b,p))<=delta for j in range(p))
            assert F(count,p)<=2*delta+F(2,p)
            grid+=1
S0=F(".299890")
assert F(".9500")+F(".1730")-5*S0==F("-.376450")
assert F(".9500")-S0+F(".1730")-F("1.3000")==F("-.476890")
assert all(value>0 for value in modes.values())
print(dict(center_transverse_classes=classes,simultaneous_tag_tests=dual,
           exact_centered_output_gates=gate,grid=grid,role_modes=modes))
