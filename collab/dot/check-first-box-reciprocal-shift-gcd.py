from fractions import Fraction as F
from itertools import product
from math import gcd

def primes(n):
    return [p for p in range(2, n+1) if all(p%d for d in range(2,1+int(p**.5)))]

cs = rays = shifts = diff = diffnonzero = 0
for p,g,s,t,k in product((19,23), (1,2,3,5,7), (29,31,37,41), (29,31,37,41), range(1,70)):
    if s==t or (s-t)%g: continue
    c0 = p*s+g*k
    if c0%p == 0: continue
    kt = k+p*((s-t)//g)
    if kt<=0: continue
    assert kt*g == c0-p*t
    assert gcd(k,kt)==gcd(k,abs(s-t)//g)
    for bound in (1,2,4,8,16,32,64):
        for d in range(1,70):
            if k%d: continue
            rs = [r for r in range(-bound,bound+1) if r and r%d==0]
            assert len(rs) == 2*(bound//d) <= 2*bound/d
    shifts+=1

for a,t,c in product((5,7,11,13), (103,107,109), range(2,59)):
    M=a*t
    if gcd(M,c)!=1: continue
    B=[b for b in primes(2*a-1) if a//2 < b < 2*a and b!=a]
    R=21
    assert M>4*a*R
    for su in range(1,2*M+1,19):
        lifts=[]
        for b in B:
            center = (b*su*pow(c,-1,M))%M
            cand = [m for m in range(-R,R+1) if (b*su-c*m)%M==0]
            assert len(cand)<=1
            if cand:
                m,=cand
                assert (m-center)%M==0
                assert (b*su-c*m)%a==0 and (b*su-c*m)%t==0
                lifts.append((b,m))
                cs+=1
        for (b,m),(bp,mp) in product(lifts,repeat=2):
            assert b*mp==bp*m
            if b!=bp:
                diff+=1
                diffnonzero+=int(m!=0)
                assert m%b==0 and mp%bp==0
            rays+=1
        assert sum(m%b!=0 for b,m in lifts)<=1

P=F('.018')
values=[]
for x,y,d,q in product(*map(lambda pair:map(F,pair),[
        ('.14995','.15005'),('.25995','.26005'),
        ('.199815','.20006'),('.5624','.5625')])):
    f=x+y+d-q
    h=2*q+f-1
    values.append((h,h+f-y-P,h+f-y-2*P,
        h+f-y-P+F('.056'),h+f-y-2*P+F('.074'),
        h-F('.174'),h-P-F('.156'),P-h))
maxima=list(map(max,zip(*values)))
assert maxima[:-1]==list(map(F,['.172660','-.057730','-.075730',
                                '-.001730','-.001730','-.001340','-.001340']))
assert maxima[-1]<0
assert diffnonzero > 0
print(shifts, cs, rays, 'shift-gcd records, unit lifts, ray checks')
print(diff, diffnonzero, 'different-b ray checks, nonzero among them')
print(len(values),'exact corners',maxima)
