from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd

@cache
def primes(c):
    return [p for p in range(3,c+1) if c%p==0 and
            all(p%d for d in range(2,int(p**.5)+1))]

def jac(x,c):
    return jac_residue(x%c,c)

@cache
def jac_residue(x,c):
    y=1
    for p in primes(c):
        t=pow(x%p,(p-1)//2,p)
        y*=(-1 if t==p-1 else t)
    return y

strata=0
for c in (15,21,35,105):
    for a,b in ((0,1),(2,3),(1,5),(1,8)):
        if gcd(a-b,c)!=1: continue
        for x,y in product(range(-8,12),repeat=2):
            d=gcd(y,c)
            cp=c//d
            expected=jac(a*b,d)
            if cp>1:
                al,be=a*pow(d,-1,cp)%cp,b*pow(d,-1,cp)%cp
                yy=y//d
                assert gcd(yy,cp)==1
                expected*=jac((x*yy-al)*(x*yy-be),cp)
            assert jac((x*y-a)*(x*y-b),c)==expected
            strata+=1

matchings=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
mixed=0
for c,T in product((15,21,35,105),(3,4,5,7)):
    ps=primes(c)
    for ma in product(matchings,repeat=len(ps)):
        D=[1]*4
        for p,pairs in zip(ps,ma):
            for i,j in pairs: D[max(i,j)]*=p
        from math import prod
        assert prod(D)==c*c
        ct=sum(1 for ss in product(range(T),repeat=4)
               if all((ss[i]-ss[j])%p==0
                      for p,pairs in zip(ps,ma) for i,j in pairs))
        hull=prod(1+F(T,di) for di in D)
        assert ct<=hull<=(1+T)**2*(1+F(T,c))**2
        mixed+=1

# Check complete paired quadratic moments with wraps in small factors.
mom=0
for c,T in ((15,4),(15,5),(21,4),(35,4)):
    a,b=0,1
    ps=primes(c)
    for tt in product(range(1,T+1),repeat=4):
        whole=1
        for p in ps:
            v=[jac(prod(U+t for t in tt),p) for U in range(p)]
            local=sum(v)**2-sum(w*w for w in v)
            whole*=local
        exact=sum(prod(jac(((X+t)*Y-a)*((X+t)*Y-b),c) for t in tt)
                  for X in range(c) for Y in range(1,c) if gcd(Y,c)==1)
        assert exact==whole
        mom+=1


from collections import Counter
asym=0
for c,d in ((105,3),(165,5),(385,5),(1001,7)):
    for P,B,x0,y0 in product((4,5,6,7),(2,3,4),(-2*c,4,c+2),(-c,4,2*c)):
        cp=c//d
        Q=(P+d-1)//d+1
        ms=[j for j in range(1,B+1) if gcd(j,cp)==1]
        cnt=Counter((x*pow(j,-1,cp)%cp,j*y%cp)
                    for j in ms for x in range(x0,x0+P)
                    for y in range(y0,y0+Q) if gcd(y,cp)==1)
        E=0
        for c1,c2 in product(ms,repeat=2):
            m1=sum((x*c2-xx*c1)%cp==0
                   for x,xx in product(range(x0,x0+P),repeat=2))
            m2=sum((c1*y-c2*yy)%cp==0 and gcd(y*yy,cp)==1
                   for y,yy in product(range(y0,y0+Q),repeat=2))
            E+=m1*m2
        assert E==sum(n*n for n in cnt.values())
        asym+=1

exps=[]
for z,s,q0 in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                     (F(".5624"),F(".5625"))):
    p0=q0-s
    pp=z+s-F(".0075")
    bm=p0-F(".0075")-pp/6
    assert p0+bm<pp
    assert bm>0 and p0>F(".0075")
    exps.append((F(7,6)*(z+s)-3*p0+F(".0075"))/12)
assert max(exps)==-F(36215,4800000)
print("divisor strata",strata,"mixed matchings",mixed,"complete moments",mom,"asymmetric collision ledgers",asym)
print("worst",max(exps),float(max(exps)))
