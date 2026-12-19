from fractions import Fraction as F
from itertools import product
from math import gcd,lcm

def divs(x): return [d for d in range(1,x+1) if x%d==0]
def det(a,b): return a[0]*b[1]-a[1]*b[0]

def opp_lattice(w,U,V,p,zp,R,X):
    rh,xi=-det(R,w)//U,det(X,w)//U
    return rh,xi, (rh-zp*xi)%p==0

phase=host=menus=mass=0
for p,U,V in ((5,21,143),(7,55,221),(11,65,133)):
    P=U*V
    for c,Z,j,l,v,z,zp in product((1,2),(1,2),(-1,1),range(-2,3),
                                  range(-2,3),(-1,0,1),(1,2)):
        if (z-zp)%p==0: continue
        R=(P-c*Z*j,-c*Z)
        X=(j,1)
        La=tuple((-(r+c*zp*x)*pow(c*(z-zp),-1,p))%p for r,x in zip(R,X))
        Lb=tuple((x-la)%p for x,la in zip(X,La))
        assert det(R,X)==P and det(La,Lb)%p
        y=[]
        for r,x,la in zip(R,X,La):
            t=(l*x+v*r)%U
            a=(t+U*((la*(l-c*z*v)-t)*pow(U,-1,p)%p))%(U*p)
            y.append(a*pow(V,-1,U*p)%(U*p))
        yi=tuple(y)
        ki=tuple((x*l+r*v-V*yy)//U for x,r,yy in zip(X,R,yi))
        assert det(R,yi)%U==det(X,yi)%U==0
        assert det(R,ki)%V==det(X,ki)%V==0
        rh,xa=-det(R,yi)//U,det(X,yi)//U
        h2,xb=-det(R,ki)//V,det(X,ki)//V
        assert (rh-c*zp*xa)%p==0 and (h2-c*z*xb)%p==0
        assert (rh-c*Z*xa)%V==0 and (h2-c*Z*xb)%U==0
        phase+=1

for f in (6,10,15,30,42):
    for ar in divs(f):
        c=f//ar
        rays=[]
        for h,a in product(range(-5,6),range(1,8)):
            if gcd(h,a)!=1: continue
            k=gcd(ar,a)
            r=-ar*h//k
            eta=gcd(ar,r)
            assert eta==ar//k
            m=gcd(h,c*a)
            assert c%m==0
            U0=c*a//m
            assert U0 and U0%k==0
            rays.append((eta,k,U0))
            host+=1
        for e1,k1,u1 in rays[::3]:
            for e2,k2,u2 in rays[::4]:
                e=gcd(e1,e2)
                assert ar//e==lcm(k1,k2) and (u1*u2)%(ar//e)==0
                menus+=1
        for E,T,W,J,D in product((1,7),(3,11),(13,19),(2,5),(2,3)):
            A=F(E,c)
            # Prime menu factor from summing E T D^2/p^2 over p~S.
            S=11
            first=F(W*J,f)*A*T/(ar*T)
            second=F(E*T*D*D,S)*F(W*J,f)/(ar*T)/(A*T)
            assert first==F(W*J*E,f*f)
            assert second/F(W*J*E,f)==F(c*D*D,f*S)/(A*T)
            mass+=1

S0,S1=F(".299890"),F(".300185")
assert 2*S1-F(".001090")-S0+F(".475000") == F(".774390") < 3*S0
assert 2*(3*S1-(F("1.300000")-F(".749815")))==F(".700740")
direct=F(".950")-S0+F(".277")-F("1.300")
recovered=F(".960")+F(".050")-F(".134")+F(".004")-S0+F(".346")-F("1.300")
assert (direct,recovered)==(F("-.372890"),F("-.373890"))
assert (F(".0085")-F(".1340"))/2+F(".1500925")+max(direct,recovered)/4==F("-.0058800")
print(dict(shared_native_maps=phase,host=host,menus=menus,joint_six_slope_mass=mass,
           direct=str(direct),recovered=str(recovered)))
