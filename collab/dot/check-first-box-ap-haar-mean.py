from fractions import Fraction as Q
from math import gcd
from itertools import product

def inv(x,p):
    return pow(x,-1,p)

def crt(rows):
    c=1
    for _,m in rows:
        assert gcd(c,m)==1
        c*=m
    return sum(a*(c//m)*inv(c//m,m) for a,m in rows)%c

def divisions(n):
    return [b for b in range(1,n+1) if n%b==0]

def mu(n):
    value,p=1,2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0:
                return 0
            value=-value
        p+=1
    return -value if n>1 else value

left=[11,13,17,19,23]
right=[31,37,41,43,47]
identity=mean=ortho=0
for ell,p,r in product([2,3,4,5,6,8,9,10],right,right):
    if p==r:
        continue
    unit=[t for t in range(ell) if gcd(t,ell)==1]
    assert sorted(u for t in unit for u in left if u%ell==t)==left
    for u,d in product(left,left):
        if u%ell!=d%ell:
            continue
        t=u%ell
        P=ell*p*r
        for A,k in product([1,7],[-9,-4,-1,1,4,9]):
            m=crt([(A*inv(t,ell),ell),(A*inv(u,p),p),
                   (A*inv(d,r),r)])
            phase=(A*k*(p*r*inv(t*p*r,ell)+ell*r*inv(ell*r*u,p)
                        +ell*p*inv(ell*p*d,r)))
            assert (phase-k*m)%P==0
            identity+=1
            wave=A*k*(p*inv(t*p*r,ell)+ell*inv(ell*r*u,p))
            assert (wave-A*k*inv(u*r,ell*p))%(ell*p)==0
            mean+=1
    # Group bucket identities for the positive r/p finite Parseval.
    for u,v in product(left,left):
        for k in [-9,-4,1,9]:
            dif=(k*inv(ell,p)*(inv(u,p)-inv(v,p)))%p
            assert (dif==0)==(u==v)
            M=ell*p//gcd(k,ell*p)
            if M>max(left):
                dif2=(k//gcd(k,ell*p)*(inv(u,M)-inv(v,M)))%M
                assert (dif2==0)==(u==v)
            ortho+=1

# Algebraic exact finite AP e.g. arbitrary integer sample entries, not a fake
# positivity assertion for an individual signed mixed table.
algebra=0
for u0,u1,d0,d1,L in product(range(-3,4),repeat=5):
    Um=Q(u0+u1,2)
    Dm=Q(d0+d1,2)
    for U,D in [(u0,d0),(u1,d1)]:
        raw=U*D-L
        projected=(U-Um)*(D-Dm)-L
        assert raw-projected==U*Dm+Um*D-Um*Dm
        algebra+=1

ram=0
for ell in range(2,70):
    for k in range(-65,66):
        val=sum(v*mu(ell//v) for v in divisions(ell) if k%v==0)
        assert abs(val)<=gcd(ell,k)
        ram+=1

z0,z1,s0,s1,q0,q1=map(Q,[".28995",".29005",".29989",".300185",".5624",".5625"])
one,two,linear,double_linear,modulus=[],[],[],[],[]
for z,s,q in product([z0,z1],[s0,s1],[q0,q1]):
    h=z+s+q-1
    one.append(2*h+q-s-2*z)
    two.append(2*h-2*z)
    linear.append(h+(q-s)/2-z)
    double_linear.append(h-(q-s))
    modulus.append(q-h)
assert max(one)==Q("-.012315")
assert max(two)==Q("-.274630")
assert max(linear)==Q("-.0061575")
assert max(double_linear)==Q("-.109580")
assert min(modulus)==Q(".409765") > max(z1,s1)
print(f"{identity} raw CRT cases, {mean} combined one-mean phases, "
      f"{ortho} exact finite Fourier buckets, {algebra} signed AP identities, "
      f"{ram} Ramanujan divisors and five exact endpoint checks passed")
