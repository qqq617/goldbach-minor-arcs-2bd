#!/usr/bin/env python3
from fractions import Fraction as F
base=-F('.289900')/2+5*F('.300185')/8-F('.1340')/4-F('.027340')/4
assert base==F('.002330625')
assert base-F('.0320')/4==F('-.005669375')<F('-.0054')
assert 3*F('.299890')>F('.290050')
print("exact moderate-G original-front exponent")
