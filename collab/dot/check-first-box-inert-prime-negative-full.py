from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def primes(N):
    return [n for n in range(2,N+1)
            if all(n%j for j in range(2,isqrt(n)+1))]

counts=[0,0,0,0]
for p,q,d,pX,A,g,a,b,s,t in [
        (11,19,5,7,2,1,3,13,23,29),
        (13,23,7,11,2,2,3,5,29,31),
        (11,29,7,13,2,1,3,5,23,31)]:
    L=p*q
    c=d*L
    assert gcd(A*g*a*b*pX*s*t,c)==1
    for h,hp in product(range(-3,4),repeat=2):
        J=a*h*t-b*hp*s
        assert (J==0)==(h==hp==0)
        n=A*g*J*pow(pX*s*t,-1,c)%c
        for D1 in range(1,2*L):
            if gcd(D1,L)>1:
                continue
            R=d*pX*D1
            assert gcd(R,L)==1
            old=pow(d*D1,-1,L)*n%L
            new=A*g*J*pow(R*s*t,-1,L)%L
            assert old==new
            counts[0]+=1
            if D1%d==0:
                counts[1]+=1
        for mu in range(-q-1,q+2):
            a1=mu*pow(p,-1,q)%q
            a2=mu*pow(q,-1,p)%p
            if mu%q==0:
                ix=0
            elif mu%p==0:
                ix=1
            else:
                ix=2
            assert (ix==2)==(gcd(mu,L)==1)
            assert ((a1*p+a2*q-mu)%L)==0
            counts[2]+=1

# Exact mark/same-amp inclusion–exclusion, including double-zero
# counterpart; integers model Gaussian-integer coefficients exactly.
def nz2(z):
    return int(z.real)**2+int(z.imag)**2

def cov(cells, predicate):
    z=sum((u*v.conjugate() for a,s,u in cells for b,t,v in cells
           if predicate(a,s,b,t)),0j)
    assert z.imag==0
    return int(z.real)

nc=0
for off in range(31):
    full=[];zero=[]
    for a,s in product((2,5,7),(13,17,19)):
        zz=complex((a*s+off)%13-6,(a+2*s-off)%11-5)
        ss=complex((a+s+off)%17-8,(a+3*s-off)%19-9)
        zero.append((a,s,zz))
        full.append((a,s,zz+ss))
    for cells in (full,zero):
        total=nz2(sum((z for a,s,z in cells),0j))
        same_a=sum(nz2(sum((z for a,s,z in cells if a==aa),0j))
                   for aa in (2,5,7))
        same_s=sum(nz2(sum((z for a,s,z in cells if s==ss),0j))
                   for ss in (13,17,19))
        both=sum(nz2(z) for a,s,z in cells)
        assert total-same_a-same_s+both==cov(cells,
                lambda a,s,b,t:a!=b and s!=t)
        nc+=1

for L in (11*29,13*31,17*37):
    ps=[s for s in primes(47) if s>=23 and gcd(s,L)==1]
    hs=range(-3,4)
    for s,t,h,hp in product(ps,ps,hs,hs):
        diff=h*t-hp*s
        assert abs(diff)<L
        eq=h*pow(s,-1,L)%L==hp*pow(t,-1,L)%L
        assert eq==(diff==0)
        if s!=t:
            assert eq==(h==hp==0)
        else:
            assert eq==(h==hp)
        counts[3]+=1

# Positive period enlargement: actual factor counts and unit periods.
nr=0
for d0,q,p in [(5,13,17),(7,19,23),(11,23,29)]:
    L=q*p
    X=range(d0,d0+13)
    R={}
    for d,x,k in product(X,X,range(13,27)):
        r=d*x*k
        if gcd(r,L)>1:
            continue
        R[r]=R.get(r,0)+1
    lo,hi=min(R),max(R)
    unit_hist=[sum(1 for r in R if r%L==v) for v in range(L)]
    assert max(unit_hist)<=1+(hi-lo)//L
    assert all(t<=sum(r%(d*x)==0 for d in X for x in X)
               for r,t in R.items())
    nr+=len(R)

E=[]
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y
    f=nu+d-q
    h=nu+d+q-1
    E.append((F(3,2)*y+2*h-nu-2*d,2*h-nu-d/2,
              2*f+h-nu,2*f-nu,h-d,-(2*x-y)))
M=tuple(max(v[i] for v in E) for i in range(6))
assert M==tuple(map(F,('-.074825','-.164810','-.142020','-.314580',
                       '-.027400','-.039850')))
assert min(counts)>0 and nc>0 and nr>0
print('exact inverse locks, including D1 nonunit inert; μ cells; h/s collisions',
      counts)
print('paired IE cases and R-positive factored values',nc,nr)
print('16 exact corners', ' '.join('%.6f'%v for v in M))
