"""Packet graph cases, primitive h affine fourth, p-axis shortening and exact powers."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter

ps=(5,7,11)
vs=(31,37,41,43)
edges=tuple((p,v,p*v) for p,v in product(ps,vs))
cases=Counter()
for edge_tuple in product(edges,repeat=4):
    p_deg=Counter(e[0] for e in edge_tuple)
    v_deg=Counter(e[1] for e in edge_tuple)
    if 1 in (*p_deg.values(),*v_deg.values()):
        cases["singleton"]+=1
        continue
    assert len(p_deg)<=2 and len(v_deg)<=2
    lcm=1
    for prime in (*p_deg,*v_deg):
        lcm*=prime
    if len(p_deg)==len(v_deg)==2:
        assert any(a[0]!=b[0] and a[1]!=b[1] and a[2]*b[2]==lcm
                   for a,b in product(edge_tuple,repeat=2))
        cases["matching"]+=1
    elif len(p_deg)==1 and len(v_deg)==2:
        assert any(a[2]*b[2]==lcm*next(iter(p_deg))
                   for a,b in product(edge_tuple,repeat=2))
        cases["one_p"]+=1
    elif len(p_deg)==2 and len(v_deg)==1:
        assert any(a[2]*b[2]==lcm*next(iter(v_deg))
                   for a,b in product(edge_tuple,repeat=2))
        cases["one_v"]+=1
    else:
        assert all(e[2]==lcm for e in edge_tuple)
        cases["all_equal"]+=1

fourth=axes=0
for (_,_,s),H in product(edges,(4,6,9)):
    digits=[h for h in range(-H,H+1) if h and gcd(h,s)==1]
    bucket=Counter((a+b)%s for a,b in product(digits,repeat=2))
    assert sum(v*v for v in bucket.values())<=len(digits)**3
    fourth+=1

for p,pp,v,vv,u,d in product(ps,ps,vs,vs,(17,19),(13,23)):
    if p==pp or v==vv:
        continue
    c=u*pp*vv
    for k in range(-3,4):
        if k:
            assert (101*p*k*pow(d*p*v,-1,c)-101*k*pow(d*v,-1,c))%c==0
            axes+=1

corners=[]
for y,d,pi,eta,a in product((F(".25995"),F(".26005")),(F(".199815"),F(".20006")),
                            (F(".49995"),F(".5")),(F(".06245"),F(".0625")),(F(0),F(".00262"))):
    sigma=pi-d+eta-a
    h=y+2*eta+2*pi-d-a-1
    b=F(".325")
    corners.append((b+2*h-2*sigma,b+3*h-2*y-sigma,3*(pi-d)+h-(eta-a)-2*(y+sigma)))
assert tuple(max(v[i] for v in corners) for i in range(3)) == (
    F("-.029900"),F("-.002080"),F("-.216790"))
assert dict(cases)==dict(singleton=19896,matching=648,one_p=108,one_v=72,all_equal=12)
assert (fourth,axes)==(36,1728)
print(sum(cases.values()),"denominator graphs;",fourth,"affine fourths;",
      axes,"exact p-axis phases;",len(corners),"closed-frame corners")
