from itertools import product
from math import gcd
from random import Random

def raw_large_e(mixed=True):
    out=[-10**12]*3
    T=443100
    E=106000
    for a,b,c,p,eta,s in product(*[(a-5,a+5) for a in (146161,147033,147325,499179,60769,147650)]):
        f=a+b+c-p-eta+s
        for g in (f-1000,f):
            for zr,ze in ((0,0),(g,0),(0,g)) if mixed else ((0,0),(g,0)):
                z=zr+ze
                for zu in (0,zr):
                    zw=zr-zu
                    for v,ch,h,d in product((0,g+2*s),(0,2000),(0,s),(0,3100)):
                        assert 0<=h<=s<2*s<T+d-E
                        beta=v-g-2*s
                        for x in (0,h,2*s,T+d-E):
                            ct=min(x,h+max(0,x-2*s))
                            base=(381952-128*d+32*zu+64*zw+64*(5*s-1000000+ch+beta+ct)
                                  +32*max(0,1000000-ch+T-x-2*E-8*s-z)
                                  +14*max(0,1000000-ch-beta-x-2*E-5*s-z))
                            align=max(0,2*(v+h-4*s-zu)+x-zr-g,
                                        2*(v+h+x-6*s-g-zu))
                            non=max(0,v+h-4*s-zr-zu-2*ze,
                                      v+h+x-6*s-zr-zu-2*ze,
                                      h+g+x-4*s-2*zr-zu-2*ze,
                                      h+g+2*x-6*s-2*zr-zu-2*ze)
                            rows=(base+64*ze,base+64*ze+32*align,base+96*ze+64*non)
                            out=[max(x,y) for x,y in zip(out,rows)]
    return tuple(out)



rng=Random(1061443)
# Check the true e-labelled rows, after both neutral gates are imposed.
echeck=parity=0
t1,t2,r,s=23,29,17,19
for _ in range(12000):
    E=rng.choice((31,37,41,43))
    k=rng.choice((-7,-3,1,4,11))
    n=rng.randint(1,90)
    j=rng.choice((-1,1))*rng.randint(1,180)
    f=rng.randint(180,980)
    h2=rng.randint(3,2000)
    J=E*j
    kap=E*n
    Jp=J+k*kap
    W=t1*f
    Wp=W+k*h2
    A=h2*J-kap*W
    if gcd(j,k*n)>1 or not Jp or not Wp or not A:
        continue
    assert gcd(J,Jp)==E and gcd(gcd(J,Jp),kap)==E
    assert A%E==0 and J*Wp-Jp*W==k*A
    if Wp%t2==0 and gcd(A,r*s*t1*t2)==gcd(W,h2)==gcd(J,r*t1)==gcd(Jp,s*t2)==1:
        echeck+=1
        parity+=A%2==0
assert echeck>30 and parity>12

# Check that the old fixed and exceptional terms are monotonically improved,
# and that the scaled true physical T_* only enlarges the allowed xi range.
for _ in range(15000):
    d=rng.randint(0,3100); E=rng.randint(106000,410000)
    xi=rng.randint(0,443100+d-E)
    b=rng.randint(0,443100+d-E-xi)
    s=rng.randint(147645,147655); z=rng.randint(0,28251)
    ch=rng.randint(0,2000); beta=-rng.randint(0,323561)
    fixed=max(0,1000000-ch-d-E+b-8*s-z)
    exc=max(0,1000000-ch-beta-xi-2*E-5*s-z)
    assert fixed<=max(0,1000000-ch+443100-xi-2*106000-8*s-z)
    assert exc<=max(0,1000000-ch-beta-xi-2*106000-5*s-z)
    assert xi<=443100+d-106000

assert raw_large_e()==(-2307904,-66592,-1403872)
print("true e-labeled unit neutral rows",echeck,"even determinant",parity)
print("exact all-h native maxima",raw_large_e(),"/256000000")
