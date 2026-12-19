from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

def inv(a,m): return pow(a,-1,m)
def rows_at(A,B,X,R,ctr):
    for l,v in product(range(-2,3),repeat=2):
        t=((l*X+v*R)*inv(B,A))%A
        n=((ctr-t)/A).__floor__()
        y=min((t+A*n,t+A*(n+1)),key=lambda q:abs(q-ctr))
        assert (X*l+R*v-B*y)%A==0
        yield l,v,y

crosses=witnesses=nonprojected=nonunit=0
for A,B,d,qq,X,R in product((15,21,35,77),(11,13,17,19),(4,9),(0,1,2),
                             (1,2,4,8,11),(-5,-3,-1,1,3,5)):
    if gcd(A,B)!=1 or gcd(X,A*B)!=1: continue
    ctr=F(qq*A,d)
    rows=list(rows_at(A,B,X,R,ctr))
    Z=(-R*inv(X,A*B))%(A*B)
    l0,v0,y0=rows[0]
    diff=[(l-l0,v-v0,y-y0) for l,v,y in rows[1:]]
    for (l,v,y),(L,V,Y) in combinations(diff[::3],2):
        DD=l*V-L*v
        x1=y*V-Y*v
        r1=l*Y-L*y
        if not (DD or x1 or r1): continue
        assert (DD*X-B*x1)%A==0 and (DD*R-B*r1)%A==0
        x2=(DD*X-B*x1)//A
        r2=(DD*R-B*r1)//A
        assert (r1+Z*x1)%A==0 and (r2+Z*x2)%B==0
        assert (r1 or x1) or (r2 or x2)
        crosses+=1
        witnesses+=2
        nonprojected+=DD==0
        nonunit+=int(gcd(x1,A)>1)+int(gcd(x2,B)>1)

mult=perp=0
for f,ar,r,xi,m in product((6,10,15,30),range(1,16),range(-9,10),range(1,10),
                           (*range(-15,0),*range(1,16))):
    if f%ar or gcd(r,xi)!=1 or (m*r)%ar: continue
    eta=gcd(r,f)
    A=ar//gcd(ar,eta)
    assert m%A==0
    mult+=1
for R,X,l,v in product(range(-17,18),range(-17,18),range(-11,12),range(-9,10)):
    if not X or not v or gcd(R,X)!=1 or X*l+R*v!=0: continue
    assert v%X==0
    perp+=1

S0,S1,D,Fmax,Eps,X0,V0,T0=map(F,(".299890",".300185",".290050",".170000",".0730",
                                   ".450925",".411010",".730955"))
assert 2*S1-F(".001090")+2*D/3+Eps/3==F(".816980")
assert F(".816980")<3*S0 and F(".816980")-S0<2*S0
assert F("1.350")+2*D+Eps-8*S0==F("-.396020")
assert 4*D/3+2*Eps/3-3*S0==F("-.464270")
assert 2*D+Eps+F(".3740")==F("1.027100")<4*S0
assert 2*D+Eps+F(".3740")-V0-2*T0< F("-.84")
# Short split and preserved determinant margins.
assert F(".665400")+D+Fmax-4*S0+Eps==F("-.001110")
assert F(".365200")+D+Fmax-3*S0+Eps==F("-.001420")
assert F(".504525")+Eps<F(".5780") and F(".354580")+Eps<F(".4280")
assert (F(".2940")-F(".289900")-F(".0182"))/2==F("-.007050")
assert (F(".2940")-F(".289900"))/2+F(".0182")-F(".027340")==F("-.007090")
assert F(".08533125")+(F("1.0060")-4*S0)/2==F("-.01144875")
raw=max(D-t*S0-z for t,z in enumerate(map(F,(".6630",".3630",".0650"))))
assert raw==F("-.372840") and (F(".0085")-F(".1340"))/2+F(".1500925")+raw/4==F("-.0058675")
print(dict(rank2_minors=crosses, synthetic=witnesses, unprojected_rank2=nonprojected,
           nonunit_witnesses=nonunit, short_eta_multiple=mult, exact_perpendicular=perp,
           raw=str(raw),linear="-.0058675"))
