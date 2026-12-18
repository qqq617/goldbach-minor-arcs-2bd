from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
Bcut=F(".111")
w={}
for x,y,d,pi,e in product(*frame):
    N=x+y; B=pi+e-d; H=N+d+pi+e-1; J=2*d-H; tau=J-d
    assert tau>0 and J<2*d
    vals={
      "low b squared-over-tau":2*d-F(1,2)+Bcut-tau/2,
      "low b linear":2*d-F(1,2)+Bcut/2,
      "low b tau":2*d-F(1,2)+tau/2,
    }
    for k,v in vals.items():w[k]=max(w.get(k,v),v)
for k,v in w.items():
    assert v<0
    print(k,f"{float(v):.12f}",str(v))

M={}
for w0,nu,c,z in product(range(1,7),range(1,7),range(-5,6),range(-5,6)):
    if gcd(w0,nu)!=1:continue
    A=w0*z-nu*c
    if 1<=A<=27:M.setdefault(A,[]).append((w0,nu,c,z))
relative=graph=slots=0
seen=set()
for A,rows in M.items():
    for (w0,nu,c,z),(w1,nu1,c1,z1) in product(rows,repeat=2):
        raw=(w1*z-nu1*c,-w1*nu+nu1*w0,c1*z-z1*c,-c1*nu+z1*w0)
        g=gcd(A,*raw); b=A//g
        s,t,v,x=(a//g for a in raw)
        assert s*x-t*v==b*b and gcd(s,t,v,x)==1 and A%b==0
        assert (s*w0+t*c)%b==(v*w0+x*c)%b==0
        assert (s*nu+t*z)%b==(v*nu+x*z)%b==0
        relative+=1
        B=(b,s,t,v,x)
        if B not in seen and b<=12:
            seen.add(B)
            cand=[T for T in range(b) if (s+t*T)%b==(v+x*T)%b==0]
            assert len(cand)==1
            T=cand[0]
            assert all(((s*a+t*d)%b==(v*a+x*d)%b==0)==((d-T*a)%b==0)
                       for a,d in product(range(b),repeat=2))
            good=[j for j in range(2*b)
                  if (c+j*w0-T*w0)%b==(z+j*nu-T*nu)%b==0]
            assert len(good)==2 and good[1]-good[0]==b
            graph+=1
        # A deterministic positive proportion of pairs really has C nonintegral.
        slots+=b>1
assert slots and graph
print("relative matrix pairs",relative,"nonintegral",slots,"distinct full graph cells",graph)

# Exact named projected holes at the two torus ends. Fixed projective
# lines have zero nonprincipal projection; genuine hits occupy one slot.
cases=0
for l in (3,5,7,11):
    for a,b,c,d in product(range(l),repeat=4):
        if (a*d-b*c)%l!=1:continue
        for ag in range(1,l):
            hits=[s for s in range(1,l) if (c*s+d*ag)%l==0]
            assert len(hits)<=1
            vals=[F(int(s in hits))-F(len(hits),l-1) for s in range(1,l)]
            assert sum(vals)==0
            assert sum(map(abs,vals))<=2
            if not (c and d):assert not hits and not any(vals)
            for q in (1,l-1):
                ys=[u for u in range(1,l) if (a*u+c*q)%l==0]
                assert len(ys)<=1
                out=[F(0)]+[F(int(u in ys))-F(len(ys),l-1) for u in range(1,l)]
                assert sum(out)==0 and sum(map(abs,out))<=2
                if not (a and c):assert not any(out)
                cases+=1
print("named torus hole cells",cases)
