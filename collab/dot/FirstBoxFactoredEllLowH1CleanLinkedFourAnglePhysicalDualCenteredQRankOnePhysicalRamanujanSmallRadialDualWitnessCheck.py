#!/usr/bin/env python3
from fractions import Fraction as F
for s,expect in [(0,'-.0061325'),(1,'-.0061050')]:
    C=F('.7060')+s*F('.3000')
    a=F('.1208425')+(C-(4+s)*F('.299890')+F('.0130')-F('.027340'))/4
    assert a==F(expect)<F('-.0054')
    m=F('.1543425')+((C+F('.290050'))/2-F('1.311965')+F('.0130')-F('.027340'))/4
    assert m<F('-.0054')
r=F('.0130')+F('1.3480625')-F('.1340')-4*F('.299890')
assert r==F('.0275025')
assert F('.1208425')+((F('1.0060')+F('.290050'))/2-F('1.311965')+r+F('.0130')-F('.027340'))/4==F('-.041851875')
assert F('.1700')+F('.0130')-F('.289950')==F('-.106950')
print("exact short-witness area and retained endpoint exponents")
