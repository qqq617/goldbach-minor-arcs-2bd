#!/usr/bin/env python3
from fractions import Fraction as Q

# Prefix exact transition comparison.
delta = Q(1,20)
prefix_small = -delta/2
prefix_large = -Q(1,16)+3*delta/4
prefix_extra_before_common_arch = -Q(1,8)+3*delta/16+Q(7,1024)
assert prefix_small == prefix_large == -Q(1,40)
assert prefix_extra_before_common_arch == -Q(557,5120)
assert prefix_extra_before_common_arch < -Q(1,16)

# S6 coefficient domination and dyadic monotonicity; linear at endpoints.
for lam in (Q(0),Q(7,64)):
    assert lam <= Q(1,4)
    assert 4*lam <= Q(3,4)+lam
    assert Q(5,4)-3*lam > 0
    assert Q(3,4)-lam > 0
    assert Q(1,4)-lam >= 0

# Ordered super-transition upper bound, all comparisons affine in eta.
for eta in (Q(0),Q(2,9)):
    expected = -Q(1,16)+9*eta/32
    extra = -Q(1,8)+(Q(1,4)+7*eta/8)*Q(7,256)+3*eta/8
    assert extra < expected
    assert Q(1,8)-eta/16 > 0
assert -Q(1,16)+9*Q(2,9)/32 == 0
assert -Q(1,16)+25*Q(2,25)/32 == 0

print("Prefix, S6-coefficient, and super-transition rational endpoint checks passed")
