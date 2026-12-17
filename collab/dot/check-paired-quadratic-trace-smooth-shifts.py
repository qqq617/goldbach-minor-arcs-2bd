from fractions import Fraction as F
from itertools import product
from collections import Counter

def mm(A,B,p):
    return [[sum(A[i][j]*B[j][k] for j in range(2))%p for k in range(2)] for i in range(2)]

def ts(t,p):
    return [[t%p,-1%p],[1,0]]

def leg(x,p):
    y=pow(x%p,(p-1)//2,p)
    return -1 if y==p-1 else y

ct=0
cp=0
for c in (35,77,143,221):
    for k,h2,h4 in product((1,2,3),(1,3,4),(1,2,3,4)):
        B=k*k*h2*h4%c
        if __import__('math').gcd(B,c)>1:
            continue
        A1=-k*(h2+h4)
        lam=A1*pow(B,-1,c)%c
        K=(2-B*lam*lam)%c
        a=(2-K)*pow(B,-1,c)%c
        b=(-2-K)*pow(B,-1,c)%c
        for h1,h3 in product(range(-2,4),repeat=2):
            M=mm(mm(ts(k*h1,c),ts(h2,c),c),mm(ts(k*h3,c),ts(h4,c),c),c)
            tr=(M[0][0]+M[1][1])%c
            assert tr==(2-k*(h1+h3)*(h2+h4)+B*h1*h3)%c
            x,y=h1+lam,h3+lam
            assert (tr*tr-4)%c==((B*B)*(x*y-a)*(x*y-b))%c
            ct+=1
for p in (5,7,11,13,17):
    for a in range(p):
        for b in range(p):
            if a==b: continue
            img={( (X-a*pow(Y,-1,p))%p,(X-b*pow(Y,-1,p))%p)
                 for X in range(p) for Y in range(1,p)}
            assert img=={(U,V) for U in range(p) for V in range(p) if U!=V}
            cp+=1

mom=0
for p in (5,7,11,13):
    for a,b in ((0,1),(1,3),(2,4)):
        for tt in product(range(1,4),repeat=4):
            v=[]
            for U in range(p):
                w=1
                for t in tt: w*=leg(U+t,p)
                v.append(w)
            L=0
            for X in range(p):
                for Y in range(1,p):
                    val=1
                    for t in tt:
                        Z=(X+t)*Y
                        val*=leg((Z-a)*(Z-b),p)
                    L+=val
            assert L==sum(v)**2-sum(x*x for x in v)
            mom+=1

ce=0
for c in (77,143,221):
    for x0,y0,P,B in product((-c,0,c-1,3*c+4),(-c-1,3,c-3,3*c+5),(2,3,4),(2,3,4)):
        C=Counter((x*pow(m,-1,c)%c,m*y%c)
                  for m in range(1,B+1) for x in range(x0,x0+P)
                  for y in range(y0,y0+P) if __import__('math').gcd(y,c)==1)
        E=sum(e*e for e in C.values())
        exact=0
        for m,mp in product(range(1,B+1),repeat=2):
            l=sum((mp*x-m*xp)%c==0 for x,xp in product(range(x0,x0+P),repeat=2))
            r=sum((m*y-mp*yp)%c==0 and __import__('math').gcd(y*yp,c)==1
                  for y,yp in product(range(y0,y0+P),repeat=2))
            exact+=l*r
        assert E==exact
        ce+=1

corners=product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),
                (F(".5624"),F(".5625")))
exps=[(F(7,6)*(z+s)-3*(q0-s)+F(".0075"))/12 for z,s,q0 in corners]
assert max(exps)==-F(36215,4800000) # exact worst corner
assert max(exps)<F("-.0075")
print("trace",ct,"bijections",cp,"moments",mom,"shifted energies",ce,
      "worst",max(exps),float(max(exps)))
