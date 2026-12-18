from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def primes(n):
    return [p for p in range(2,n+1)
            if all(p%j for j in range(2,isqrt(p)+1))]

def inv(x,m):
    return pow(x,-1,m) if m>1 else 0

def period_sum_is_one(r,m):
    # 1/m * sum_j e_m(jr), using exact finite orbit multiplicities.
    r %= m
    hist={}
    for j in range(m):
        t=j*r%m
        hist[t]=hist.get(t,0)+1
    if len(hist)==1:
        assert hist=={0:m}
        return 1
    gg=gcd(r,m)
    assert set(hist)==set(range(0,m,gg)) and set(hist.values())=={gg}
    return 0

nc=nphase=ntrace=nenergy=0
dps=(5,7,13,17,19)
marks=(11,13,17,19,23,29)
for d,a,s,t in product(dps,(2,3),marks,marks):
    if s==t or d in (s,t) or gcd(d,a)>1:
        continue
    seen={}
    for h,hp in product((-3,-2,-1,1,2,3),repeat=2):
        raw=h*t-hp*s
        assert raw!=0
        lhs=(a*h*inv(s,d)-a*hp*inv(t,d))%d==0
        assert lhs==(raw%d==0)
        if lhs:
            u=raw//d
            assert u and gcd(u,s*t)==1
            assert u not in seen
            seen[u]=(h,hp)
            for q,p,pX,D1 in [(31,37,41,43),(41,31,37,47)]:
                L=q*p
                assert gcd(d*pX*D1*s*t,L)==1
                before=a*raw*inv(d*pX*D1*s*t,L)%L
                after=a*u*inv(pX*D1*s*t,L)%L
                assert before==after
                nphase+=1
        ntrace+=1
    nenergy+=len(seen)

for d,q,a,g,pX in product((11,13,17), (37,41), (3,5), (1,2,4,7),
                          (19,23,29)):
    if gcd(g,a)>1 or gcd(g*a,pX*q)>1:
        continue
    for m in (g,g*a):
        th=q*inv(pX,m)%m
        i=d*th%m
        assert i==(d*q*inv(pX,m))%m
        for s,t in product((11,13,17,31,37,43),repeat=2):
            assert ((s-i)%m==0 and (t-i)%m==0)==(
                (s-t)%m==0 and period_sum_is_one(s-d*th,m)==1)
            nc+=1

nsame=0
for d,H in product(dps,(2,6,10,25)):
    hs=[j for j in range(-H,H+1) if j]
    for h in hs:
        assert sum((hp-h)%d==0 for hp in hs)<=1+2*H//d
        nsame+=1

nsamp=0
for L,m,q,XX,DD in [(7*11,6,7,(13,17,19),(13,19)),
                     (13*23,30,23,(7,11,13),(19,23)),
                     (11*47,14,47,(17,19,23),(11,17,19))]:
    vals={}
    for pX,D1 in product(XX,DD):
        R=pX*D1
        if gcd(R,L)>1 or gcd(pX*q,m)>1:
            continue
        z=inv(R,L)
        th=q*inv(pX,m)%m
        vals.setdefault(z,set()).add((R,pX,D1,th))
        assert R*z%L==1
    seen=sum(len(v) for v in vals.values())
    nsamp+=seen
    assert seen<=len(XX)*len(DD)
    for z,entries in vals.items():
        RR={t[0] for t in entries}
        assert all((R* z-1)%L==0 for R in RR)
        assert len(RR)<=1+(max(RR)-min(RR))//L
        for R in RR:
            assert all(R%pX==0 for r,pX,D1,th in entries if r==R)

E=[]
p0=F('.018')
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    nu=x+y
    f=nu+d-q
    h=nu+d+q-1
    E.append(( p0/2+2*f+h-(nu+x)/2,
               p0/2+2*f+h-(nu+x)/2+x-y,
               3*y+h-x-2*(y+d),
               3*y+h-y-2*(x+d),
               f+h-y,f+2*h-nu,2*f-y,
               f+p0-x,x-y))
M=tuple(max(r[i] for r in E) for i in range(9))
assert M==tuple(map(F,('-.002995','-.112995','-.117215','-.007115',
        '-.039730','-.017120','-.164530','-.084290','-.109900')))
assert min(nc,nphase,ntrace,nenergy,nsame,nsamp)>0
print('assigned class, exact d cancellation, d grouping, unique digits',
       nc,nphase,ntrace,nenergy)
print('same-mark residue checks, actual sample rows',nsame,nsamp)
print('16 exact corners', ' '.join('%.6f'%z for z in M))
