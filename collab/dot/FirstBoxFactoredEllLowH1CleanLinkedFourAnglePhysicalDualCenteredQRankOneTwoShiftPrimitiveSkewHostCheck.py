from fractions import Fraction as F
from itertools import product
from math import gcd

def divs(x): return [d for d in range(1,x+1) if x%d==0]
Q=13*17
host=unit=nonunit=fmenus=joint=rect=0
for f in (6,10,15,30,42,66):
    for ar in divs(f):
        c=f//ar
        for rh,x in product(range(-13,14),range(1,21)):
            if gcd(rh,x)!=1 or gcd(x,Q)!=1: continue
            z=(rh*pow(c*x,-1,Q))%Q
            assert (rh-z*c*x)%Q==0
            m=gcd(rh,c*x)
            assert m==gcd(rh,c) and c%m==0
            H,U=rh//m,c*x//m
            assert gcd(H,U)==1 and (H-z*U)%Q==0
            host+=1
            k=gcd(ar*rh,x)
            r0,xi0=-ar*rh//k,x//k
            assert k==gcd(ar,x)
            assert (r0+f*xi0*z)%Q==0 and gcd(r0,xi0)==1
            if gcd(r0,f)==1:
                assert k==ar and U%ar==0
                unit+=1
                for Xb in (-7,-2,1,9):
                    physical_X=c*Xb
                    forms={(u*v,u,v) for u in divs(abs(physical_X)) for v in divs(abs(U))}
                    assert (f,c,ar) in forms
                    fmenus+=1
            else:
                assert ar//gcd(ar,r0)==k and U%k==0
                nonunit+=1
        # Exact mass in one scale before a comparable f dyad is substituted.
        for E,T,W,J,D,Hcap in product((1,5),(3,7),(11,17),(2,9),(2,4),(5,11)):
            A=F(E,c)
            first=F(W*J,f)*A*T/(ar*T)
            assert first == F(W*J*E,f*f)
            second=F(E*T*D*D)*F(W*J,f)*Hcap/(A*T)/(ar*T)
            assert second/F(W*J*E,f)==F(c*D*D,f)*Hcap/(A*T)
            joint+=1
            Rq=F(f*Q,E)
            Xq=F(Q,T)
            assert F(ar*T,1)/Rq == A/Xq == A*T/Q
            rect+=1

assert F(".148355")-2*F(".1040")==F("-.059645")
raw1=F(".6500")+F(".1040")+F(".1730")-F("1.3000")
raw2=F(".0500")+F(".6600")-F(".1340")+F(".3460")-F("1.3000")
assert (raw1,raw2)==(F("-.373000"),F("-.378000"))
base=(F(".0085")-F(".1340"))/2+F(".1500925")
assert base+max(raw1,raw2)/4==F("-.0059075")
print(dict(host_primitive=host, f_unit_exact=unit, nonunit_exact=nonunit,
           physical_f_menu=fmenus, joint_mass=joint, rectangle_ratios=rect,
           direct_raw=str(raw1), recovered_raw=str(raw2)))
