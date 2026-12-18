from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",
    ".49995 .50000",".06245 .06250"))
worst={}
for x,y,d,p,e in product(*frame):
    N=x+y; B=p+e-d; H=N+d+p+e-1; J=2*d-H
    tau=J-d; kap=d+B-N; G=N-B-F(".018")
    assert N+B+J==1 and 0<tau<d and 0<kap and 0<G and H<d
    a={
       "V=0 constant":3*d-F(1,2)-J,
       "V=0 length":3*d-F(1,2)-J+(G-tau)/2,
       "E=0 both p' hits":5*d/2-F(1,2)+(kap-J)/2,
       "general b596":d-F(1,2)+F(".596")/2,
       "general j568":d-F(1,2)+(tau+F(".568"))/2,
       "W=0":3*d-F(1,2)-J+tau/2,
       "middle W-congruence b796":d/2-F(1,2)+F(".796")/2,
       "middle W-congruence j768":d/2-F(1,2)+(tau+F(".768"))/2}
    for k,v in a.items():worst[k]=max(worst.get(k,v),v)
assert tuple(worst.values())==tuple(map(F,("-.127280","-.126150","-.037380",
    "-.001940","-.002090","-.113580","-.001970","-.002120")))
for k,v in worst.items(): print(k,f"{float(v):.9f}",v)

# Arithmetic at the two real hit primes. Also check the full r' projective
# correspondence when the middle numerator Delta vanishes, or U=0.
unit_tests=bottom_hits=projective_tests=output_hits=0
for p in (3,5,7):
    mats=[(w,n,c,(1+n*c)*pow(w,-1,p)%p)
          for w,n,c in product(range(1,p),range(p),range(p))]
    for i,M in enumerate(mats):
        w,n,c,z=M
        W,N,C,Z=mats[(37*i+7)%len(mats)]
        for g,gp,s in product(range(1,p),repeat=3):
            bot=lambda r1,r2,gg:(r1*s+r2*gg)%p==0
            if bot(c,z,g) and bot(C,Z,gp):
                assert (gp*c*Z-g*C*z)%p==0
                bottom_hits+=1
            if not c or not z: assert not bot(c,z,g)
            unit_tests+=1
        for s,g,t in product(range(1,p),repeat=3):
            U=(w*s+n*g)%p; V=(c*s+z*g)%p
            all_hits=[de for de in range(p) if (t*V+de*U)%p==0]
            assert all_hits==([] if U==0 else [-t*V*pow(U,-1,p)%p])
            projective_tests+=p
        for t in range(1,p):
            de=-t*c*pow(w,-1,p)%p; dep=-t*C*pow(W,-1,p)%p
            if de and dep:
                assert (c*W*dep-C*w*de)%p==0
                output_hits+=1

# Under a true two-prime CRT, fixed t,s leave one class modulo rp.
crt_tests=0
for r,p in ((3,5),(5,7),(7,11)):
    for a,b,start,L in product(range(r),range(1,p),(-13,-1,0,4),(1,6,17,93)):
        t=a+r*((b-a)*pow(r,-1,p)%p)
        seq=range(start,start+L)
        assert sum(x%r==a and x%p==b for x in seq)==sum(x%(r*p)==t for x in seq)
        hit=sum(x%r==a and x%p==b for x in seq)
        rHarm=sum(x%p==b for x in seq)*F(1,r+1)
        pHarm=sum(x%r==a and x%p!=0 for x in seq)*F(1,p-1)
        assert hit<=1+F(L,r*p) and rHarm<=F(1+F(L,p),r+1)
        assert pHarm<=F(1+F(L,r),p-1)
        crt_tests+=1

# Integer primitive bottom and top witnesses, with signed rows and both scales.
low_tests=top_tests=0
for c,z,g,gp in product(range(-8,9),range(-8,9),range(1,9),range(1,9)):
    if not c or not z: continue
    h=gcd(c,z); C=c//h; Z=z//h; K=gcd(gp*C,g*Z)
    assert (g*gp)%K==0
    Cp,Zp=gp*C//K,g*Z//K
    assert gcd(Cp,Zp)==1 and gp*c*Zp-g*Cp*z==0
    for sign,hp in product((-1,1),range(1,5)):
        assert gcd(sign*hp*Cp,sign*hp*Zp)==hp
        low_tests+=1
for w,n,g,gp in product(range(1,13),range(1,13),range(1,9),range(1,9)):
    if gcd(w,n)!=1:continue
    h=gcd(gp*w,g*n); W,N=gp*w//h,g*n//h
    assert gcd(W,N)==1 and gp*w*N-g*W*n==0
    top_tests+=1

# Exact signed E=0 ratio, its denominator-content formula, and nonzero
# common-gcd proof reconstructed from the primed column.
ratios=0
for W,C,alpha,beta,d,dp in product(range(1,10),range(-5,6),
        range(-6,7),range(1,7),(1,3),(1,2,5)):
    if not alpha or not C or gcd(W,C)!=1 or gcd(alpha,beta)!=1: continue
    a0=gcd(alpha,W); b0=gcd(beta,C)
    q=gcd(beta*W,alpha*C)
    assert q==a0*b0
    wp=dp*beta*W//q; cp=dp*alpha*C//q; w=d*W; c=d*C
    assert gcd(wp,cp)==dp
    assert F(wp,w)==F(dp*(beta//b0),d*a0)
    assert F(cp*w,c*wp)==F(alpha,beta)
    assert c*wp*alpha-cp*w*beta==0
    ratios+=1
assert min(bottom_hits,output_hits,crt_tests,low_tests,top_tests,ratios)>0
print("local gate tests",unit_tests,"two bottom hits",bottom_hits,
      "middle projective tests",projective_tests,"two output hits",output_hits)
print("CRT windows",crt_tests,"bottom primitive reconstructions",low_tests,
      "top primitive reconstructions",top_tests,"signed column ratios",ratios)
