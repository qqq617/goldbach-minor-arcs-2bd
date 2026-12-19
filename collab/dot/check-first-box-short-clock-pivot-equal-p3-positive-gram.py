from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter

crt=inject=out=restricted=0
for ell,g,p1,p3,T,tj,v,s,b,f,d,k in product(
        (5,8,11), (1,2), (7,), (13,), (1,5), (-3,1), (-3,1,4),
        (-5,-2,1,3), (-11,17), (1,2), (1,3), (-3,1,2)):
    if gcd(ell*p1,g*p3)>1 or gcd(v,ell)>1 or gcd(s*f*b,p3)>1:continue
    m=s*f*g*v-b
    if m%p3==0:continue
    q=ell*p3
    x=k*pow(p1,-1,q)%q
    yL=pow(v,-1,ell)
    yp=(s*f*pow(m,-1,p3))%p3
    y=(yL*p3*pow(p3,-1,ell)+yp*ell*pow(ell,-1,p3))%q
    a=(-tj*p3*pow(p3,-1,ell)-T*ell*pow(ell,-1,p3))%q
    exact=(-tj*(x%ell)*pow(p3,-1,ell)*yL*p3 - T*pow(ell,-1,p3)*(x%p3)*yp*ell)%q
    assert a*x*y%q==exact
    assert gcd(a,q)==gcd(tj,ell)
    crt+=1

p3=11
for ell,V,J,b,f,g in product((13,17,23), (4,13,25,50), (2,11,23,58), (-13,9), (1,2), (1,2,3)):
    assert gcd(ell*p3,g)==1 and gcd(b*f,p3)==1
    seen=Counter();subl=Counter()
    for v,s0 in product(range(-V,V+1),range(-J,J+1)):
        m=s0*f*g*v-b
        if gcd(v,ell)>1 or gcd(s0*m,p3)>1:continue
        yy=(pow(v,-1,ell),s0*f*pow(m,-1,p3)%p3)
        seen[yy]+=1
        if s0%7==0:subl[yy]+=1
    for cnt in seen.values():
        assert cnt<=(2*V//ell+1)*(2*J//p3+1)
        out+=1
    for cnt in subl.values():
        assert cnt<=(2*V//ell+1)*(2*J//(7*p3)+1)
        restricted+=1

for ell in range(19,55):
    qq=ell*11
    seen={}
    for p,k in product((5,7),range(-7,8)):
        if gcd(p,qq)>1 or k%p==0:continue
        key=k*pow(p,-1,qq)%qq
        assert key not in seen
        seen[key]=(p,k)
        inject+=1
print(f'{crt} exact two-local phases, {inject} injected inputs, {out} genuine output multiplicities, {restricted} prime-divisible-s corrections')

ext=[('.14995','.15005'),('.25995','.26005'),('.199815','.20006'),('.49995','.50000'),('.06245','.06250')]

vs=[]
for X,Y,D,p,e in product(*[tuple(map(F,a)) for a in ext]):
 N=X+Y; B=p+e-D; J=1-N-B; L=N+J-D
 vs.append([F('.006')+L-F('.5'),F('.006')+(N+L)/2-F('.5'),
            F('.006')+F('.485')-F('.5'),F('.006')+(N+F('.485'))/2-F('.5'),
            F('.004')+2*D-(B+J),J-2*D])
got=tuple(map(max,zip(*vs)))
assert got==tuple(map(F,('-.056400','-.070150','-.009000','-.046450','-.185780','-.172115')))
print(f'{len(vs)} corners: {list(map(float,got))}')
