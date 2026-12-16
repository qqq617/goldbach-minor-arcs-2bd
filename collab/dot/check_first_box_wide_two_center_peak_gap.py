from fractions import Fraction as F
from itertools import product
from math import gcd
cnt=0
for p in (11,13,17,19,23):
    w=[1+3*v*v for v in range(p)]; W=sum(w)
    for n,v,D in product(range(-p,p+1),range(p),(p-1,p+3,2*p+4)):
        if n%p:
            assert {(v+n*pow(d,-1,p))%p for d in range(1,p)}==set(range(p))-{v}
            mass=sum(w[(v+n*pow(d,-1,p))%p] for d in range(-D,D+1) if d%p)
            assert mass<=W*(1+(2*D+1)//p)
        assert sum((n+delta)%p==0 for delta in range(-4,5))<=1
        cnt+=1
assert cnt==9063
Q,QQ=31*37*41,43*47*53
cnt=0
for d,dd,t,tt in product(range(-12,13),range(-12,13),(-3,-2,-1,1,2,3),(-3,-2,-1,1,2,3)):
    if gcd(d,Q)==gcd(dd,QQ)==1:
        assert tt*Q*dd-t*QQ*d!=0
        cnt+=1
assert cnt==20736
mx=[-1,-1,-1]
for z,s,q,g in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625')),map(F,('.2895','.29010'))):
    p=q-s;h=z+s+q-1;v=s-h;f=z-p;D=h+2*s-g;U=D+3*s-g
    X=F('.13');vs=s-f;v0=v+F('.0027')
    assert X<s<D and f<s
    E=[(U+D)/2+F('1.5')*v+(vs+X)/2-4*s,(U+D)/2+v+v0/2-F('3.5')*s,(U+D)/2+F('1.5')*v-F('3.5')*s]
    mx=[max(x,y) for x,y in zip(mx,E)]
assert mx==[F('-.0091075'),F('-.05889'),F('-.06024')]
print('9063 cap AP; 20736 signed nonzero locks; corners:',*[float(x) for x in mx])
