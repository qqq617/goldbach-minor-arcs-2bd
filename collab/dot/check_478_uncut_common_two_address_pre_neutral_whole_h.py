from itertools import product
from random import Random
from fractions import Fraction
from math import gcd

rng=Random(899313)
primes=(17,19,23,29,31,37,41,43)
passing=neg_h=left_gcd=right_gcd=0
for _ in range(18000):
    r,s,t1,t2=rng.sample(primes,4)
    L=r*s*t1*t2
    d=rng.randint(1,12)
    k=rng.choice([-1,1])*rng.randint(1,11)
    delt,b=rng.randint(1,11),rng.randint(1,11)
    f=rng.choice([-1,1])*rng.randint(10,130)
    W=d*t1*f
    rp=0 if abs(k)==1 else (t1*f)*pow(t2,-1,abs(k))%abs(k)
    f2=rp+abs(k)*rng.randint(-24,24)
    Wp=d*t2*f2
    h20=(t2*f2-t1*f)//k
    assert (t2*f2-t1*f)%k==0
    h2=d*h20
    kap=rng.choice([-1,1])*rng.randint(1,56)
    J=rng.choice([-1,1])*rng.randint(1,92)
    Jp=J+k*kap
    Ab=h2*J-kap*W
    if not Jp or not f2 or not h20 or not Ab or gcd(L,Ab*d*k*delt*b)>1:
        continue
    if J%r==0 or Jp%s==0:
        continue
    assert h20*J==Ab//d+kap*t1*f and (Wp//d)%t1!=0
    assert J*Wp-Jp*W==k*Ab
    x1=(-b*W*pow(delt*J,-1,r))%r
    x2=(-b*Wp*pow(delt*Jp,-1,s))%s
    v=x1+r*((x2-x1)*pow(r,-1,s)%s)
    if v>r*s//2:
        v-=r*s
    assert 2*abs(v)<=r*s and v%r==x1 and v%s==x2
    c1=delt*J*v+b*W; c2=delt*Jp*v+b*Wp
    assert c1%r==0 and c2%s==0
    assert J*c2-Jp*c1==b*k*Ab
    assert c1 and c2
    passing+=1
    neg_h+=v<0
    left_gcd+=gcd(J,Jp)==1
    right_gcd+=gcd(J,Jp)>1

# Explicit integer-axis checks before imposing the opposite prime gate.
only_left=only_right=0
for J,Jp,k,b,dd,v,Ab0 in product((2,-5,23),(3,-11,19),(-3,2),(1,4),(1,2),(-8,1),(13,-29)):
    # Put either initial or terminal carrier at zero, keeping the determinant nonzero.
    W=-dd*J*v
    Wp=-dd*Jp*v+k*Ab0
    Ab=J*Ab0
    c1=dd*J*v+W
    c2=dd*Jp*v+Wp
    assert c1==0 and c2==k*Ab0
    assert J*c2-Jp*c1==k*Ab
    only_left+=1
    W=-dd*J*v+k*Ab0
    Wp=-dd*Jp*v
    Ab=-Jp*Ab0
    c1=dd*J*v+W
    c2=dd*Jp*v+Wp
    assert c2==0 and c1==k*Ab0
    assert J*c2-Jp*c1==k*Ab
    only_right+=1

for S,J0,G,d in product((17,53,113),(700,1250),(2,5,7),(1,2,13,37)):
    B=Fraction(J0,G)
    W0=S*J0
    # S from the whole h/digit-block and S from the first neutral prime.
    assert S*S*B*Fraction(J0,d)/(S*W0*B)==Fraction(1,d)

def raw_corners(vertices,mixed=True):
    out=[-10**12]*3
    T=443100
    for a,b,c,p,eta,s in product(*[(a-5,a+5) for a in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-eta+s
        for g in (f-1000,f):
            for zr,ze in ((0,0),(g,0),(0,g)) if mixed else ((0,0),(g,0)):
                z=zr+ze
                for zu in (0,zr):
                    zw=zr-zu
                    for v,ch,(h,d) in product((0,g+2*s),(0,2000),vertices):
                        assert 0<=h<2*s<T+d
                        beta=v-g-2*s
                        for x in (0,h,2*s,T+d):
                            ct=min(x,h+max(0,x-2*s))
                            base=(381952-128*d+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                                  +32*max(0,1000000-ch+T-x-8*s-z)
                                  +14*max(0,1000000-ch-beta-x-5*s-z))
                            align=max(0,2*(v+h-4*s-zu)+x-zr-g,
                                        2*(v+h+x-6*s-g-zu))
                            non=max(0,v+h-4*s-zr-zu-2*ze,
                                      v+h+x-6*s-zr-zu-2*ze,
                                      h+g+x-4*s-2*zr-zu-2*ze,
                                      h+g+2*x-6*s-2*zr-zu-2*ze)
                            rows=(base+64*ze,base+64*ze+32*align,base+96*ze+64*non)
                            out=[max(x,y) for x,y in zip(out,rows)]
    return tuple(out)


rect=[(0,0),(36800,0),(0,3100),(36800,3100)]
assert all(0<=h<=38000 and 0<=d<=44000 and 2*h+d<=76700 for h,d in rect)
assert raw_corners(rect)==(-2618624,-2618624,-46464)
assert 2984+36800-147645==-107861
assert 36800+2000-147645==-108845
assert 2984-3100==-116
assert passing>2000 and neg_h>1000 and left_gcd>1000 and right_gcd>400
print("passing",passing,"negative lift",neg_h,"both gcd scopes",left_gcd,right_gcd)
print("pre-mask zero-carrier checks",only_left,only_right,"exact wedge",raw_corners(rect))
