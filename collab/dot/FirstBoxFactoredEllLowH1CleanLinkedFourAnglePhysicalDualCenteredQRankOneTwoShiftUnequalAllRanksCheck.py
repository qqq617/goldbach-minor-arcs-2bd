from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,prod

# Shared role 0 is q, 1,2,3 are the true p roles. If all genuine
# remaining angles agree there must be real unchanged q roles.
patterns=0
mixed=0
for shared0,shared1 in product(range(4),repeat=2):
    shared=(shared0,shared1)
    slots=[(side,role) for side,role in product((0,1),range(4)) if role!=shared[side]]
    for n in (0,1,2):
        for removed in combinations(slots,n):
            remain=set(slots)-set(removed)
            possible=all(sum(a==b and r!=0 for (a,r) in remain)<=1 for b in (0,1))
            if (shared0==0) != (shared1==0):
                assert not possible
                mixed+=1
            if possible:
                assert shared0!=0 and shared1!=0 and n==2 and all(r!=0 for a,r in removed)
                assert {a for a,r in removed}=={0,1}
                assert all((side,0) in remain for side in (0,1))
                assert len(remain)==4
                patterns+=1
# Actual integer zero carrier forces divided horizontal and vertical coordinates.
zero=0
for c,z,X in product(range(1,19),range(-15,16),range(-12,13)):
    if not X: continue
    R=-c*z*X
    if gcd(R,X)!=1: continue
    assert abs(X)==1 and (R,X) in ((-c*z,1),(c*z,-1))
    zero+=1

# Original width correlation for every two surviving p-width types.
width=0
for xx in product(range(10),repeat=3):
    for i,j in product(range(3),repeat=2):
        assert max(xx)+xx[i]+xx[j]-2*sum(xx)<=max(xx)
        width+=1

S0,S1=F(".299890"),F(".300185")
assert 2*S1-F(".001090")-S0+F(".3600")==F(".659390")<3*S0
assert F(".290050")/2+F(".7200")/2==F(".505025")
assert 3*S0-F(".3600")+F(".730955")==F("1.270625")
safe=F(".7200")-S0+F(".3460")-F("1.141965")
unsafe=7*S1+F(".3460")-2*F("1.270625")-3*F(".147155")+F(".0720")
assert (safe,unsafe)==(F("-.375855"),F("-.463420"))
base=(F(".0085")-F(".1340"))/2+F(".1500925")
assert base+max(safe,unsafe)/4==F("-.00662125")
print(dict(zero_roles_patterns=patterns,mixed_q_p_cases=mixed,zero_carriers=zero,width_cases=width,
           safe=str(safe),unsafe=str(unsafe)))
