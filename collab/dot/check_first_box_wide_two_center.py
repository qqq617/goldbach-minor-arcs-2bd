from fractions import Fraction as F
from itertools import product
from math import gcd
n = 0
for p in (5, 7, 11, 13):
    w = [F(1+i*i) for i in range(p)]
    total = sum(w)
    K = [[w[i]*int(i==j)-w[i]*w[j]/total for j in range(p)] for i in range(p)]
    assert all(sum(row)==0 for row in K)
    for a,b in product(range(p),repeat=2):
        lhs = [F(0)]*p
        rhs = [F(0)]*p
        for i,j in product(range(p),repeat=2):
            k=(a*i-b*j)%p
            lhs[k] += K[i][j]
            rhs[k] -= w[i]*w[j]/total
        for i in range(p):
            rhs[((a-b)*i)%p] += w[i]
        assert lhs==rhs
        n += 1
assert n==364
n=0
for p0,Q in ((5,77),(7,65),(11,35),(13,77)):
    for d,a,k,v in product(range(1,14),range(-12,13),range(-2,3),range(p0)):
        if gcd(d,Q*p0)!=1 or gcd(a,Q)!=1:
            continue
        r=a*pow(d,-1,Q)%Q
        nu=Q*k-p0*r
        assert gcd(nu,Q)==1 and (d*nu+p0*a)%Q==0
        kap=(d*nu+p0*a)//Q
        assert v*kap%p0==v*k*d%p0
        n+=1
assert n==32710
n=0
for u in (5,7,11):
    for Q,QQ,d,dd,t,tt in product(range(1,u),repeat=6):
        z=Q*dd*tt*pow((QQ*d*t)%u,-1,u)%u
        assert F(int(z==1))-F(1,u-1)==F(int((Q*dd*tt-QQ*d*t)%u==0))-F(1,u-1)
        n+=1
assert n==1050752
mx={}
for z,s,q,g in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625')),map(F,('.2895','.29010'))):
    p=q-s
    h=z+s+q-1
    v=s-h
    d=h+2*s-g
    U=d+3*s-g
    f=z-p
    w=h-f
    assert w==2*q-1 and f>0 and s-f>v+F('.0027') and 3*s<U<4*s and 2*v>z
    E={'one':(p-z)/2+U-F('4.5')*s+F('1.5')*v+w/2,
       'two':p/2+U+F('1.5')*v-5*s+w/2,
       'three':p/2+U/2-F('3.5')*s+2*v+w/2,
       'short-axis':-f-v,
       'other-axis':3*s-g+2*v-f-4*s}
    assert all(e<F('-.006') for e in E.values())
    for key,e in E.items():
        mx[key]=max(mx.get(key,-1),e)
expected={'one':'-.006265','two':'-.0113825','three':'-.024315',
          'short-axis':'-.17489','other-axis':'-.32153'}
assert mx=={k:F(e) for k,e in expected.items()}
print('weighted center: 364; line frequencies: 32710; ell locks: 1050752; corners:',expected)

# Positive full true-u t-lock adds only the tiny folded principal term.
principal_max = [None]*3
for z,s,q,g in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),
                        map(F,('.5624','.5625')),map(F,('.2895','.29010'))):
    p=q-s
    h=z+s+q-1
    v=s-h
    f=z-p
    area=h+5*s-2*g
    vsharp=s-f
    terms=(p-z+area/2-5*s/2+vsharp/2,
           p-z+area-5*s+v+vsharp/2,
           p-z+area/2-7*s/2+3*v/2+vsharp/2)
    for i,a in enumerate(terms):
        principal_max[i]=a if principal_max[i] is None else max(principal_max[i],a)
assert principal_max==list(map(F,('-0.104395','-0.170175','-0.182960')))
print('added principal overlap maxima:', list(map(float,principal_max)))
