from fractions import Fraction as F
from itertools import product
from cmath import exp, pi

def e(x):
    return exp(2j*pi*float(x%1))
def inv(a,p):
    return pow(a,-1,p)

# All branches including products of at least two primes in c inclusion-exclusion.
P=(5,7,11); outside=13
for x,k,L in product(range(-6,7),range(-6,7),product(range(-1,2),repeat=3)):
    r=F(0)
    for bits in product((0,1),repeat=4):
        if not bits[3] and x%outside: continue
        z=F((-1)**sum(bits))
        for b,p,l in zip(bits,P,L):
            if b: z/=p
            elif (x+k*l)%p: z=F(0); break
        if bits[3]: z/=outside
        r+=z
    s=F(x%outside==0)-F(1,outside)
    for p,l in zip(P,L): s*=F((x+k*l)%p==0)-F(1,p)
    assert r==s
for p in (7,11,17):
    weights=(F(3,2),F(-2),F(1,3))
    for k in range(p):
        vals=[sum(b*(F((x+k*l)%p==0)-F(1,p)) for l,b in enumerate(weights))
               for x in range(p)]
        assert sum(vals)==0
        got=sum(t*t for t in vals)/p
        expected=(sum(b*b for b in weights) if k else sum(weights)**2)/p-sum(weights)**2/p**2
        assert got==expected

# Each a is deliberately valid in n B' - n' B = c a.
p,q,v,w=7,11,13,17
for c,d,f,z,a in product((2,3,5),(-2,-1,1,2),(-2,-1,1,2),range(-1,2),range(-1,2)):
    for layout in ("first","second","cross"):
        if layout=="first": pp,qq=p,w; B,Bp=q,w
        elif layout=="second": pp,qq=v,q; B,Bp=p,v
        else: pp,qq=v,p; B,Bp=q,v
        n=c*a*inv(Bp,B)%B+B*z
        nn=(n*Bp-c*a)//B
        left=e(F(n*d*inv(p,q),q)-F(nn*f*inv(pp,qq),qq))
        if layout=="first":
            right=e(F(c*a*d*inv(p*w,q),q)+F(c*a*f*inv(p*q,w),w))
        elif layout=="second":
            right=e(F(n*(d-f),p*q)+F(c*a*(f-d)*inv(v*q,p),p)+F(c*a*f*inv(v*p,q),q))
        else:
            right=e(F(-n*f,p*q)+F(c*a*f*inv(v*q,p),p)+F(c*a*(d+f)*inv(v*p,q),q))
        assert abs(left-right)<1e-9
endpoints=product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),map(F,(".5624",".5625")))
rows=[]
for n,s,Q in endpoints:
    h=n+s+Q-1; d=F(".070")
    rows.append((3*h+F(3,2)*d-2*n,3*h+2*d-2*s,3*h+d+F(".0027")-2*s,
                 3*h+F(3,2)*F(".081")-2*n))
out=tuple(map(max,zip(*rows)))
assert out==tuple(map(F,("-.016895","-.002165","-.069465","-.000395"))),out
print("short-shell CRT, mean-zero third leg, true overlaps and corners:",*[float(x) for x in out])
