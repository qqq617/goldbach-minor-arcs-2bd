#!/usr/bin/env python3
from fractions import Fraction as F
for s,e in [(0,'-.0093825'),(1,'-.0093550')]:
    C=F('.7060')+s*F('.3000')
    assert F('.1208425')+(C-(4+s)*F('.299890')-F('.027340'))/4==F(e)
    m=F('.1543425')+((C+F('.290050'))/2-F('1.311965')-F('.027340'))/4
    assert m<=F('-.0184775')
assert -F('.289900')/2-F('.299890')/8-F('.1340')/4+((F('1.0060')+F('.290050'))/2+F('.171815')-F('.027340'))/4 ==F('-.01781125')
print("exact joint radial left front using held native menu")
