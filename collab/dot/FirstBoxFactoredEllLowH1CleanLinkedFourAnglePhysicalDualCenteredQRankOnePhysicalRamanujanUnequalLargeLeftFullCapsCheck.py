#!/usr/bin/env python3
from fractions import Fraction as F
S=F('.300185'); E=F('.599280'); ET=F('1.311965')
D=(8*S-ET)/2
assert D==F('.5447575')
assert E+3*S-ET/2==F('.8438525')<3*F('.299890')
assert E+4*S-ET/2==F('1.1440375')<4*F('.299890')
assert -F('.289900')/2+5*S/8-F('.262215')/4==F('-.022888125')
assert F('.1543425')+(D-ET)/4==F('-.037459375')
assert F('.1208425')+(D+F('.171815')-ET)/4==F('-.028005625')
print("true unequal determinant, global content and large-lcm original-front powers")
