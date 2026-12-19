#!/usr/bin/env python3
from fractions import Fraction as F
for s,x,y,z in [(0,'-.00568625','-.04311125','-.00577125'),(1,'-.00565875','-.00561125','-.00574375')]:
    C=F('.7070')+s*F('.3000')
    S=F('.299890')
    b= -F('.289900')/2-S/8
    assert b + C/4-s*S/4==F(x)<F('-.0054')
    assert b + ((C+F('.290050'))/2+F('.058775'))/4==F(y)<F('-.0054')
    assert b+(F('.7340')+s*F('.3000')-F('.027340'))/4-s*S/4==F(z)<F('-.0054')
assert F('.1208425')+((F('1.0070')+F('.290050'))/2-F('1.311965'))/4==F('-.0450175')
assert F('.1543425')+(-F('.892100')+F('.171815'))/4==F('-.02572875')
print("exact true one-aperture, second-minimum and nonradial front corners")
