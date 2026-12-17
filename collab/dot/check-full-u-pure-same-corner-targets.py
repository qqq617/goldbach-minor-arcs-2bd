"""Deterministic fixed-corner IE layouts and native masked B0 band tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations

states=Counter()
legal=((0,0),(1,0),(0,1),(2,0),(0,2),(1,2),(2,1))
for allsrc in product(legal,repeat=3):
    marked=tuple(i|j for i,j in allsrc)
    union=marked[0]|marked[1]|marked[2]
    if union!=3:
        continue
    c=marked.count(3)
    z=marked.count(0)
    a,b=marked.count(1),marked.count(2)
    j=2+2*z+a+b
    if c==0:
        assert (a,b,z) in ((1,1,1),(2,1,0),(1,2,0))
        typ="two-edges" if z else "3,2-once"
    elif c==1 and z==2:
        assert j==6
        typ="double"
    elif c==1 and z==1:
        assert j==5 and a+b==1
        typ="3,2-twice"
    else:
        assert j<=4
        typ="small-j"
    states[typ]+=1
assert states=={"two-edges":24,"3,2-once":48,"double":6,"3,2-twice":48,"small-j":164}

physical=0
for cc,s,t,p,q in ((77,13,17,19,23),(85,11,13,19,23),(91,17,19,23,29)):
    for n in range(-140,141):
        h1,h2=q*n,p*n
        X=p*q*n%cc
        k=(p*q*n-X)//cc
        for tag,other in ((s,p),(s,q),(t,p),(t,q)):
            h=h1 if other==p else h2
            assert (h%tag==0)==(n%tag==0)
            if h%tag==0:
                assert (X+cc*k)%tag==0
                assert (X*pow(tag,-1,cc)-(X+cc*k)//tag)%cc==0
                # Same-lift band on the unmarked genuine prime.
                opp=q if other==p else p
                assert (X*pow(opp,-1,cc)-(p*q*n)//opp)%cc==0
            physical+=1
        if h1%s==0 and h2%t==0:
            assert n%(s*t)==0
        if h1%t==0 and h2%s==0:
            assert n%(s*t)==0

for z,s,q in product(map(F,(".28995",".29005")),
                     map(F,(".29989",".300185")),
                     map(F,(".5624",".5625"))):
    h=z+s+q-1
    assert 2*h>s>z>h
    assert 2*(h-F(".0027"))>z
    assert 2*h-z<=F(".015420")
print(sum(states.values()),"deterministic mixed placements",dict(states),
      ";",physical,"simultaneous marked/same-lift band checks and exact corners")
