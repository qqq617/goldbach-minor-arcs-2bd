from fractions import Fraction as F
from itertools import product
from math import gcd,prod

def divs(pp):
    return tuple(prod(p for p,u in zip(pp,m) if u) for m in product((0,1),repeat=len(pp)))
def reduced(q,x): return x%q if q>1 else 0

cosets=steps=witnesses=nonunit=lags=0
for pp,rr in (((3,5),(7,11)),((5,7),(11,13)),((7,11),(13,17))):
    Q,Qp=prod(pp),prod(rr)
    N=Q*Qp
    bX=next(z for z in range(8,100,4) if gcd(z,N)==1)
    for bR,c,l,v,g1,g2 in product(range(-5,6),(1,2),range(-6,7),range(-5,6),divs(pp),divs(rr)):
        if gcd(bR,bX)!=1: continue
        Z=(-bR*pow(c*bX,-1,N))%N
        g=g1*g2
        Q1,Q2=Q//g1,Qp//g2
        qa=lambda x: reduced(Q1,x*pow(Q2,-1,Q1)) if Q1>1 else 0
        y,z=qa(l*bX),qa(l*bR*v)
        assert F((l*bX-c*Z*bX*v)*g*pow(Qp,-1,Q),Q)%1==F(qa(l*bX+v*bR),Q1)%1
        assert F(g*bX*pow(N,-1,4),4)%1==0
        steps+=1
        k,w=(l*bX-Q2*y)//Q1,(l*bR*v-Q2*z)//Q1
        assert Q2*y+Q1*k==l*bX and Q2*z+Q1*w==l*bR*v
        assert (z+c*Z*y*v)%Q1==0
        assert (w+c*Z*k*v)%Q2==0
        witnesses+=2
        nonunit+=int(gcd(y*v,Q1)>1)+int(gcd(k*v,Q2)>1)
        # For each lag, exact y condition and the second phase lattice condition.
        for lh,yy in ((l,y),(0,0),(v,qa(v*bR)),(l+v,qa((l+v)*bX+v*bR))):
            if (bX*lh+bR*v-Q2*yy)%Q1==0:
                zh=l*yy-y*lh
                assert (l*bR*v-Q2*zh)%Q1==0
                lags+=1
    # Explicit CRT a classes and constant-on-coset Fourier phases.
    for e1,e2,dv,ni,X in product(divs(pp),divs(rr),range(-3,4),range(-4,5),range(-4,5)):
        e=e1*e2
        aa=[a for a in range(e) if (a+dv)%e1==0 and a%e2==0]
        assert len(aa)==1
        a=aa[0]
        Z=(-pow(bX,-1,N))%N
        bR=1
        R=-Z*X-N*ni//e
        nn=ni-e*(bR+Z*bX)//N
        assert R+bR==-Z*(X+bX)-N*nn//e
        assert F(a*ni,e)%1==F(a*nn,e)%1
        assert F(a*ni,e)%1==F(-a*(R+Z*X),N)%1
        cosets+=1

D,S0,S1,Fmax,Xmin,Xmax=map(F,(".290050",".299890",".300185",".170000",".450925",".468605"))
assert 7*S0/2-Xmax==F(".581010")
H=[F(s) for s in (".6630",".3630",".0650")]
main=max(D-i*S0-H[i] for i in range(3))
th=max(i*S1+H[i] for i in range(3))
assert main==F("-.372840") and th<F(".665400")
assert D+F(".665400")+Fmax-4*S0==F("-.074110")
assert F(".665400")+D-F(".001090")-2*S0==F(".354580")
assert F(".665400")+D+Fmax-Xmin==F(".674525")
assert D-2*S0-F(".075155")==F("-.384885")
assert -S0-F(".075155")==F("-.375045")
final=(F(".0085")-F(".1340"))/2+F(".1500925")+main/4
assert final==F("-.0058675")<F("-.0054")
print(dict(cosets=cosets,steps=steps,witnesses=witnesses,nonunit_witnesses=nonunit,
           nested_lags=lags,high_direction_ratio=str(main),linear=str(final)))
