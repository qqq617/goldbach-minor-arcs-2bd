from fractions import Fraction as F
from itertools import product
from math import gcd

def finite():
    nunit=nzero=nleft=0
    for p in (7,11,13,17):
        for d,v2,n2 in product(range(1,p),range(-3,4),range(-2*p,2*p+1)):
            a2=d*v2+n2
            w=(a2*pow(d,-1,p))%p
            assert w==(v2+n2*pow(d,-1,p))%p
            if n2%p:
                assert (w-v2)%p
                assert d==n2*pow((w-v2)%p,-1,p)%p
                nunit+=1
            else:
                assert w==v2%p
                nzero+=1
        for n1 in range(-2*p,2*p+1):
            for X in range(0,p):
                vals=[de for de in range(-X,X+1) if (n1-de)%p==0]
                assert len(vals)<=2
    for Q1,Q2 in ((7*11*13,17*19*23),(11*13*17,19*23*29)):
        for d1,d2,t,tp in product(range(1,21),range(1,21),(-3,-2,-1,1,2,3),
                                   (-3,-2,-1,1,2,3)):
            if gcd(Q1,d1)!=1 or gcd(Q2,d2)!=1:
                continue
            assert Q1*d2*tp!=Q2*d1*t
            nleft+=1
    return nunit,nzero,nleft

def corners():
    rows=[]
    for z,s,q,g in product(map(F,('.28995','.29005')),
                           map(F,('.29989','.300185')),
                           map(F,('.5624','.5625')),
                           map(F,('.2895','.29010'))):
        h=z+s+q-1; v=s-h; d=h+2*s-g; a=3*s-g; p=q-s; U=d+a; w=v+F('.0032')
        def n0(E): return z+(p+z+s+E)/2-(2*z+4*s+2*v)
        def nt(E): return z+(z+s+z+E)/2-(2*z+4*s+2*v)
        base=a+U+5*v+2*w-s
        deg=a+U+5*v+w
        ncentral=n0(2*U+4*v-h)
        principal=z+(z+s+2*p-z+U-h+4*s+4*v)/2-(2*z+4*s+2*v)
        rows.append((nt(base+F('.254')), n0(base+F('.28')),nt(deg),nt(base+F('.254')-v),
                     nt(deg-v),ncentral,principal))
    m=tuple(max(col) for col in zip(*rows))
    assert m==tuple(map(F,('-.0063075','-.007175','-.05864','-.0801325','-.132465',
                          '-.0662225','-.01695'))),m
    return tuple(map(float,m))

if __name__=='__main__':
    print('p0 AP, zero local, nonzero full t lifts:',finite())
    print('true correlated exponents:',corners())
