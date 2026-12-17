#!/usr/bin/env python3
"""Finite projection/injection and exact frame audit for native J principal gamma."""
from fractions import Fraction as F
from itertools import product
from math import gcd

cases = primitive_tail = 0
for P,j0,c,x in ((5,6,17*19,13),(7,4,23*29,19),(11,9,31*37,27)):
    b=P*j0
    M=c*b
    X0=x*b*pow(b,-1,c)%M # the exact lift x0 (c), 0 (b)
    assert X0%c==x and X0%b==0
    for v,a in product(range(1,31),range(-24,25)):
        if not a or gcd(v,M)!=1:
            continue
        gamma=a*pow(v,-1,b)%b
        phase=F(a*X0*pow(v,-1,M),M)
        target=F(a*x*pow(b*v,-1,c),c)
        assert (phase-target).denominator==1
        assert (gamma%P!=0)==(a%P!=0)
        if gamma%P==0:
            y=x*pow(j0,-1,c)%c
            assert (target-F((a//P)*y*pow(v,-1,c),c)).denominator==1
        else:
            primitive_tail+=gcd(gamma,b)>1
        for g0 in range(j0):
            assert (gamma%j0==g0)==((a-g0*v)%j0==0)
        cases+=1
assert primitive_tail>0

# Orthogonal primitive-at-P tail classes; averaging is exact over each true tail.
projections=0
for P,j0 in ((5,6),(7,4),(11,9)):
    b=P*j0
    source={z:F((z*z+4*z+3)%13-6) for z in range(b) if z%P}
    for t in range(j0):
        keys=[z for z in source if z%j0==t]
        assert len(keys)==P-1
        s=sum((source[z] for z in keys),F(0))
        mean=s/(P-1)
        assert sum((source[z]**2 for z in keys),F(0)) == (
              s*s/(P-1)+sum(((source[z]-mean)**2 for z in keys),F(0)))
        projections+=1


# Reconstruction even if b's large prime cancels out of g/(d b).
total = survived = cancelled = 0
fibres = {}
for u,r,j0 in product((59,67,71),(1009,1013),(1,2)):
    c=u*r
    for d in (17,19,23,29,31,37,41,43,47):
        for g in range(1,min(d,(u-d)//2+1)):
            if (u-d)%g:
                continue
            for P in (5,7,11,13):
                b=j0*P
                if b>=d:
                    continue
                pure=F(g,d*b)
                old=107*g*pow(d*b,-1,c)%c
                key=(u,r,j0,old)
                if key in fibres:
                    assert fibres[key][0]==pure
                    assert fibres[key][1]==d
                else:
                    fibres[key]=(pure,d)
                assert pure.denominator%d==0 and (u-d)%g==0
                if g%P==0:
                    assert pure.denominator%P!=0
                    assert (u-d)%P==0
                    cancelled+=1
                else:
                    assert pure.denominator%P==0
                    survived+=1
                total+=1
assert min(survived,cancelled)>0
print("left records:",total,"fibres:",len(fibres),
      "surviving large prime:",survived,"canceled large prime:",cancelled)

corners=0
maxima=[F(-9)]*6
for n,r,ell,l,tail,q in product(*[tuple(map(F,s.split())) for s in (
    ".25995 .26005",".29989 .300185",".199815 .20006",
    ".06245 .0625","0 .00262",".5624 .5625")]):
    h=n+r+l+q-1
    sig=r+l
    C0=n+r
    xs=(h-sig+r/2+5*tail,
        r+h-2*sig+r/2+4*tail,
        h-sig-l+r/2+3*tail,
        3*h/2-l-n+7*tail/2,
        2*h-2*C0+2*tail,
        3*r+h-2*C0)
    rhs=h-sig-l+3*tail+(3*sig+h-l+tail-C0-n)/2
    assert xs[3]==rhs
    maxima=list(map(max,maxima,xs))
    corners+=1
assert maxima==list(map(F,("-.0142575","-.0793275","-.0819475","-.0355275","-.74476","-.03458")))
print("phase/class checks:",cases,"tail-only nonunits:",primitive_tail,
      "orthogonal projections:",projections)
print("corners:",corners,"relative/shape exponents:",*[str(x) for x in maxima])
