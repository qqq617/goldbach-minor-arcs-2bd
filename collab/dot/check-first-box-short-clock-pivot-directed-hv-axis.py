from fractions import Fraction as F
from itertools import product
from cmath import exp
from math import gcd, pi

def e(n,m):return exp(2j*pi*(n%m)/m)

local=means=phase=0
for p in (3,5,7,11,13,17,19):
    for C in range(1,p):
        for k in range(p):
            total=sum((int(x*y%p==C)-F(1,p))*e(-k*x,p)
                      for x,y in product(range(p),repeat=2))/p**2
            assert abs(total+1/p**2)<5e-12
            local+=1
    for a in range(1,p):
        assert abs(sum(e(-a*pow(z,-1,p),p) for z in range(1,p))/p+1/p)<5e-12
        means+=1
for p3,p4,beta,c,k,s,f in product((3,5,7),(11,13),(-2,-1,1,2),(1,17),(-3,-1,1,5),(-5,-2,1,7),(1,2)):
    if gcd(s*f,p3*p4)>1 or gcd(beta*c*k,p4)>1:continue
    full=(-beta*c*p3*k*pow(s*f,-1,p3*p4))%(p3*p4)
    small=(-beta*c*k*pow(s*f,-1,p4))%p4
    assert abs(e(full,p3*p4)-e(small,p4))<5e-12
    phase+=1

fake=0
for v,T,q,u0 in product((-8,-5,-3,-1,1,2,6,9),(-4,1,3,16),range(1,41),(-8,-1,0,1,22)):
    g=gcd(v,q)
    n=v*(T-u0)
    assert gcd(n,q)==g*gcd(T-u0,q//g)
    ram=sum(e(n*r,q) for r in range(q) if gcd(r,q)==1)
    assert abs(ram)<=gcd(n,q)+1e-9
    fake+=1
print(f'{local} centered zero Fourier coefficients, {means} signed local unit means, {phase} full-to-small CRT, {fake} exact fake-row gcd and Ramanujan bounds')

ext=[('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),('.49995','.50000'),('.06245','.06250')]

vals=[]
for X,Y,D,p,e in product(*[tuple(map(F,a)) for a in ext]):
 N=X+Y; B=p+e-D; J=1-N-B; U=B+J; LL=N+J
 all_modes=F('.008')+D+F('1.5')*F('.520')-1
 outside_active=F('.008')+D+F('1.5')*(LL-D)-1
 vals.append((all_modes,outside_active,D+LL-1,D+U-1,D+N-1,J-D-F('.003')))
got=tuple(map(max,list(zip(*vals))[:5]))
gap=min(list(zip(*vals))[5])
assert got==tuple(map(F,('-.011940','-.135540','-.162280','-.209840','-.389840')))
assert gap==F('.024400')
print(f'{len(vals)} corners: {list(map(float,got))}; min s gap {float(gap):.6f}')
