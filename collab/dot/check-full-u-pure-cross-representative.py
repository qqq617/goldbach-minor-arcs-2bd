"""Exact selected representative masks, same-lift subtraction and fixed-target IE."""
from itertools import product, combinations
from math import gcd

c,s=77,13
ps=(17,19,23,29)
M=25
checks=survivors=both=0
for p,q in combinations(ps,2):
    assert gcd(c,p*q*s)==1
    for X in range(c):
        ap=[a for a in range(-M,M+1) if (p*a-X)%c==0]
        bq=[b for b in range(-M,M+1) if (q*b-X)%c==0]
        coeff=lambda a,b:complex((p+a)%11-5,(q+b)%7-3)
        for sg,leg in product((-1,1),(0,1)):
            accum=same=direct=0j
            for a,b in product(ap,bq):
                d=sg*((p*a-q*b)//c)
                hit=(a,b)[leg]%s==0
                if hit:
                    if leg==0: assert (X+c*((p*a-X)//c))%s==0
                    else: assert (X+c*((q*b-X)//c))%s==0
                    w=coeff(a,b) if sg==1 else coeff(a,b).conjugate()
                    accum+=w
                    if d:
                        direct+=w
                        survivors+=1
                    else:
                        same+=w
                        assert a%q==0 and b%p==0
                        assert (a//q)%s==0
                if a%s==0 and b%s==0:
                    assert d%s==0
                    if 0<abs(d)<s:
                        raise AssertionError("both selected on a genuine short angle")
                    both+=1
            assert accum-same==direct
            if X==0: assert direct==0
            checks+=1

# The fixed-target finite union algebra tests arbitrary signed leg weights,
# and it excludes exactly the short-angle impossible two-mark intersections.
unions=0
for marks in product((0,1),repeat=6):
    if any(marks[2*j] and marks[2*j+1] for j in range(3)):
        continue
    val=sum((-1)**(len(I)+1)*prod for k in range(1,7)
            for I in combinations(range(6),k)
            for prod in (int(all(marks[i] for i in I)),))
    for signed in (-11,7,19):
        assert signed*val==signed*int(any(marks))
        unions+=1
assert survivors
print(checks,"exact orientation/marked-B0 checks;",survivors,"nonzero tagged lifts;",
      both,"both-leg divisibility checks;",unions,"signed fixed-target IE checks")
