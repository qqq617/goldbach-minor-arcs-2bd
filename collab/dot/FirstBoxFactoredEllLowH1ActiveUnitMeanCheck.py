#!/usr/bin/env python3
"""Exact local unit split, signed true rows and the full-j normalized bound."""
from fractions import Fraction as F
from itertools import product
from math import gcd

checks=[0]*8
for s,lo,hi,side in product((11,13,17,19), (1,2,4), (5,7,10), (-1,1)):
    assert 0<lo<=hi<s
    # Integer sample of smooth signed j-test: all physical j are away from zero
    # and the nearest nonzero s multiple. Values can have either sign.
    v={side*j:(j*j-3*j+2)/F(j+1) for j in range(lo,hi+1)}
    tot=sum(v.values())
    a=[sum(w for j,w in v.items() if (j-t)%s==0) for t in range(s)]
    z=[s*w-tot for w in a]  # common J_1^{-1} factored out
    assert a[0]==0 and z[0]==-tot
    assert sum(z)==0
    z_non=[]
    for t in range(s):
        m=F(sum(z[(u*t)%s] for u in range(1,s)),s-1)
        assert m==F(z[0],s-1)*(s*int(t==0)-1)
        zi=z[t]-m
        assert zi==(0 if t==0 else s*(a[t]-F(tot,s-1)))
        z_non.append(zi)
        checks[0]+=1
    assert sum(z_non[1:])==0 and z_non[0]==0
    checks[1]+=1

R0=(17,19,23)
R1=(29,31,37)
P=(41,43)
PP=(47,53)
for c,U in product((-83,-35,-7,-1,1,7,35,83),(28,38,74,121)):
    C=abs(c)
    for r,s,p,pp in product(R0,R1,P,PP):
        if gcd(c,r*s*p*pp)>1: continue
        rows={}
        for a0 in range(-U,U+1):
            if not a0 or gcd(c,a0)>1: continue
            x=r*a0
            ts=(x*pow(c,-1,s))%s
            tp=(x*pow(c,-1,p))%p
            tpp=(x*pow(c,-1,pp))%pp
            assert (ts==0)==(a0%s==0)
            assert (tp==0)==(a0%p==0)
            assert (tpp==0)==(a0%pp==0)
            assert int(ts==0)+int(tp==0)+int(tpp==0)<=1
            if ts==0:
                a1=a0//s
                assert x==r*s*a1 and a1!=0
                rows.setdefault(x%C,[]).append(a1)
                checks[2]+=1
                if C==1: checks[3]+=1
            if tp==0:
                a1=a0//p
                assert x==r*p*a1 and ts!=0 and tpp!=0
                checks[4]+=1
        for seq in rows.values():
            assert len(seq)<=1+(2*(U//s))//C
            for x,y in product(seq,repeat=2):
                assert (x-y)%C==0
    for r,s,p,rr,ss,pp in product(R0,R1,P,R0,R1,P):
        if r*s==rr*ss:
            assert r==rr and s==ss
            checks[5]+=1
        if r*s*p==rr*ss*pp:
            assert r==rr and s==ss and p==pp
            checks[6]+=1

# Corner of the full original linear reference minus the active-mean gain.
out=[]
for n,s,q,b in product(*[(F(a),F(b)) for a,b in (
        ('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),
        ('.2899','.2903'))]):
    off=q/4+s-3*n/4-3*b/4
    diag=3*q/4+s-F(1,2)-3*b/4
    out.append(max(off,diag)-3*s/8)
    checks[7]+=1
# The compact statement evaluates independently at the worst original reference
# and at the smallest possible S. Simultaneous corners are slightly stronger.
assert max(out)<=F('-.10653625')
assert F('.0059225')-3*F('.29989')/8==F('-.10653625')
assert all(checks)
print("finite active-mean, row units and corner checks",checks)
print("joint corner / stated conservative power",float(max(out)),-.10653625)
